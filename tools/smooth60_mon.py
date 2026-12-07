#!/usr/bin/env python3
"""„60 fps” pentru TOȚI monștrii (Marius, 7 dec 2026: „faci toți monștrii și boșii 60 fps”).

Pornește de la originalele HD (art/mon_hd/mon_X.webp, celule 480×400), face cadrele intermediare cu aceleași reguli ca
tools/smooth60.py (boss), apoi: scară 0,7× (ca foile actuale) + tăierea marginilor goale (tools/trim_sheet.py) →
assets/mon_X_s.webp. Memoria rămâne ~la fel (mai multe cadre, dar fără margini goale).

  python3 tools/smooth60_mon.py /tmp/enemy.json orc [goblin ...]   → art/mon60.json (meta pentru ENEMY: sheet, grid, anim)
  /tmp/enemy.json = ENEMY din index.html (node tools/dump_enemy.js index.html /tmp/enemy.json)

Reguli:
- walk / idle în buclă: ×3 dacă TOATE trecerile au warp_err ≤ 12, altfel bucla rămâne originală;
- attack / skill / smash: ×2 la pregătire și revenire; telegraful (hit-2), lovitura (hit-1) și IMPACTUL rămân curate
  (warp_err > 8 → fără intermediar, cadrul sursă ținut); timpii = monDur() din joc, împărțiți (ds);
- rage / rebirth: ×2 unde se poate (ds);
- hurt / die: pas egal ×2 (die folosește DA.d în joc) – unde nu se poate, cadrul e ținut (același index, nu ocupă loc).
"""
import json, sys, os
import numpy as np
from PIL import Image
sys.path.insert(0, os.path.dirname(__file__))
import smooth60
from smooth60 import Sheet, warp_err, inter, ERR_MAX, flows, remap, pm, unpm

def _semi(a): return int(((a[..., 3] > .12) & (a[..., 3] < .8)).sum())
def inter_ng(i, j, A, B, t):
    """intermediar FĂRĂ amestec (7 dec, goblin #MV1): un picior care apare / dispare ar ieși „fantomă” transparentă →
    prima jumătate = doar A împins spre B, a doua = doar B tras înapoi (forma se schimbă dintr-o dată, dar curat)."""
    fab, fba = flows(i, j, A, B)
    return unpm(remap(pm(A), fab, t)) if t < .5 else unpm(remap(pm(B), fba, 1 - t))
def inter_safe(s, i, j, t, log):
    a = inter(i, j, s.c[i], s.c[j], t); base = max(1, (_semi(s.c[i]) + _semi(s.c[j])) / 2)
    if _semi(a) > 3.2 * base:
        log.append(f'{i}->{j} fantomă ({_semi(a)/base:.1f}×) → fără amestec'); return inter_ng(i, j, s.c[i], s.c[j], t)
    return a

SC = .7
EMAX = {'sover': 13.5}   # verificat cadru cu cadru (7 dec): fără fantome. wolf / prowler / cking la 13.5 aveau picioare dublate → mersul original

def mdur(fr, d, hit, heavy):
    T = max(0, hit - 2); r = []
    for i in range(len(fr)):
        r.append(d * (3.4 if heavy else 2.6) if i == T else d * .55 if T < i < hit else d * 1.8 if i == hit else d * 1.05 if i > hit else d)
    return r

class MSheet(Sheet):
    """Sheet cu cadrele sursă refolosite (același cadru sursă = același index)."""
    def __init__(s, *a, **k):
        super().__init__(*a, **k); s.src = {}
    def addsrc(s, i):
        if i not in s.src: s.src[i] = s.add(s.c[i])
        return s.src[i]
    def loopm(s, frames, k=3, emax=12):
        errs = [warp_err(i, frames[(n + 1) % len(frames)], s.c[i], s.c[frames[(n + 1) % len(frames)]]) for n, i in enumerate(frames)]
        if max(errs) > emax:
            s.log.append(f'buclă {frames[0]}..{frames[-1]}: err max {max(errs):.1f} → originală'); return [s.addsrc(i) for i in frames], 1
        r = []
        for n, i in enumerate(frames):
            j = frames[(n + 1) % len(frames)]; r.append(s.addsrc(i))
            r += [s.add(inter_safe(s, i, j, q / k, s.log)) for q in range(1, k)]
        return r, k
    def oncem(s, frames, ds, k=2, clean=()):
        r, nd, mp = [], [], {}
        for n, i in enumerate(frames):
            mp[n] = len(r); last = n == len(frames) - 1
            tw = None if (last or n in clean) else s.tween(i, frames[n + 1], k)
            r.append(s.addsrc(i))
            if tw:
                nd.append(ds[n] / k)
                for a in tw: r.append(s.add(a)); nd.append(ds[n] / k)
            else: nd.append(ds[n])
        return r, [round(x, 4) for x in nd], mp
    def even(s, frames):
        """pas egal ×2: intermediar sau cadrul ținut (același index)."""
        r = []
        for n, i in enumerate(frames):
            r.append(s.addsrc(i))
            if n < len(frames) - 1:
                tw = s.tween(i, frames[n + 1], 2); r.append(s.add(tw[0]) if tw else r[-1])
        return r

def build(E, typ):
    smooth60._F.clear()   # cache-ul de flux e pe indici de cadre → golit pentru fiecare monstru
    T = E[typ]; g = T['grid']; name = os.path.basename(T['sheet']).replace('_s.webp', '.webp')
    src = T.get('src') or f'art/mon_hd/{name}'
    n = g['cols'] * g['rows']
    S = MSheet(src, g['cols'], n, rows=g['rows'])
    out = {}; seen = {}
    for a, A in T['anim'].items():
        fr = A['f']; key = tuple(fr)
        if A.get('loop'):
            if len(fr) == 1: out[a] = {'f': [S.addsrc(fr[0])], 'd': A['d'], 'loop': True}; continue
            if ('L', key) in seen: f, k = seen[('L', key)]
            else: f, k = S.loopm(fr, emax=EMAX.get(typ, 12)); seen[('L', key)] = (f, k)
            out[a] = {'f': f, 'd': round(A['d'] / k, 4), 'loop': True}
        elif a in ('attack', 'skill', 'smash') and A.get('hit') is not None:
            h = A['hit']; heavy = a != 'attack'
            f, ds, mp = S.oncem(fr, mdur(fr, A['d'], h, heavy), 2, clean=(max(0, h - 2), h - 1, h))
            out[a] = {'f': f, 'd': A['d'], 'ds': ds, 'hit': mp[h]}
        elif a in ('hurt', 'die'):
            f = S.even(fr); out[a] = {'f': f, 'd': round(A['d'] / 2, 4)}
        else:   # rage, rebirth
            f, ds, mp = S.oncem(fr, [A['d']] * len(fr), 2); out[a] = {'f': f, 'd': A['d'], 'ds': ds}
    # scară 0,7× + tăierea marginilor (aceeași pentru toate celulele)
    cw, ch = round(S.cw * SC), round(S.ch * SC)
    cells = [Image.fromarray((a * 255).astype(np.uint8), 'RGBA').resize((cw, ch), Image.LANCZOS) for a in S.out]
    x0, y0, x1, y1 = cw, ch, 0, 0
    for im in cells:
        bb = Image.fromarray((np.array(im)[..., 3] > 6).astype(np.uint8) * 255).getbbox()
        if bb: x0, y0, x1, y1 = min(x0, bb[0]), min(y0, bb[1]), max(x1, bb[2]), max(y1, bb[3])
    x0, y0 = max(0, x0 - 4), max(0, y0 - 4); x1, y1 = min(cw, x1 + 4), min(ch, y1 + 4)
    w, h = x1 - x0, y1 - y0
    cols = 10; rows = -(-len(cells) // cols)
    sh = Image.new('RGBA', (cols * w, rows * h), (0, 0, 0, 0))
    for k, im in enumerate(cells): sh.paste(im.crop((x0, y0, x1, y1)), ((k % cols) * w, (k // cols) * h))
    assert sh.size[0] <= 4096 and sh.size[1] <= 4096, sh.size
    path = f'assets/{name[:-5]}_s.webp'; sh.save(path, quality=88, method=6)
    b = g['box']
    box = {'w': round(b['w'] * w / cw, 5), 'h': round(b['h'] * h / ch, 5),
           'x': round(b['x'] + b['w'] * x0 / cw, 5), 'y': round(b['y'] + b['h'] * y0 / ch, 5)}
    mb0 = (g['cols'] * cw) * (g['rows'] * ch) * 4 / 2**20; mb1 = sh.size[0] * sh.size[1] * 4 / 2**20
    return {'sheet': path, 'grid': {'cols': cols, 'rows': rows, 'box': box}, 'anim': out,
            'info': {'nf': len(cells), 'src_nf': n, 'cell': [w, h], 'MB': [round(mb0, 1), round(mb1, 1)], 'log': S.log}}

if __name__ == '__main__':
    E = json.load(open(sys.argv[1])); res = {}
    mp = 'art/mon60.json'; old = json.load(open(mp)) if os.path.exists(mp) else {}
    for t in sys.argv[2:]:
        m = build(E, t); old[t] = m
        print(t, m['info']['nf'], 'cadre', m['info']['cell'], 'MB', m['info']['MB'], *m['info']['log'], sep='  ', flush=True)
    json.dump(old, open(mp, 'w'), indent=0)
