"""„60 fps” pentru foile existente (Marius, 6 dec 2026): cadre intermediare calculate dinainte cu optical flow (OpenCV DIS).
Telefonul doar afișează cadrele – nimic calculat în joc. Foaia originală NU se schimbă: se scrie una nouă (<nume>_s.webp),
folosită doar în luptă (paginile PETS / DRONES rămân pe foaia veche → aceeași memorie acolo).

  python3 tools/smooth60.py pet1      → assets/pet1_f1_s.webp + JSON (A, D, hit, sk) pentru PET_FORMS[0].bt
  python3 tools/smooth60.py drone1    → assets/drone_f1_s.webp + JSON (idle, atk, ti, ta) pentru DRONE_FORMS[0].bt
  python3 tools/smooth60.py boss      → assets/mon_boss1_s.webp + JSON (anim cu ds) pentru ENEMY.boss
  (pet1..pet4, drone1..drone4, boss)

Reguli (aceleași ca la eroul ★1, tools/build_hero_b1.py):
- buclele (idle / walk / plutire): ×3 cadre, durata / 3, inclusiv trecerea ultimul → primul;
- atacurile: ×2 doar la pregătire și la revenire; lovitura (cadrele dinaintea impactului) rămâne curată;
- dacă fluxul nu „prinde” mișcarea (warp_err > 8, ex. o armă care se întoarce brusc) → fără cadru intermediar (ar ieși fantome),
  cadrul sursă e ținut în locul lui (aceeași durată totală).
"""
import json, sys, os
import numpy as np, cv2
from PIL import Image

DIS = cv2.DISOpticalFlow_create(cv2.DISOPTICAL_FLOW_PRESET_MEDIUM)
ERR_MAX = 8

def gray(a):
    rgb = a[..., :3] * a[..., 3:] + .5 * (1 - a[..., 3:])
    return cv2.cvtColor((rgb * 255).astype(np.uint8), cv2.COLOR_RGB2GRAY)
def pm(a): return np.dstack([a[..., :3] * a[..., 3:], a[..., 3:]])
def unpm(p):
    a = p[..., 3:]; rgb = np.where(a > 1e-4, p[..., :3] / np.maximum(a, 1e-4), 0)
    return np.dstack([np.clip(rgb, 0, 1), np.clip(a, 0, 1)])
def remap(p, f, t, sign=-1):
    h, w = f.shape[:2]; gx, gy = np.meshgrid(np.arange(w), np.arange(h))
    return cv2.remap(p, (gx + sign * t * f[..., 0]).astype(np.float32), (gy + sign * t * f[..., 1]).astype(np.float32),
                     cv2.INTER_LINEAR, borderMode=cv2.BORDER_CONSTANT, borderValue=0)
_F = {}
def flows(i, j, A, B):
    if (i, j) not in _F: _F[(i, j)] = (DIS.calc(gray(A), gray(B), None), DIS.calc(gray(B), gray(A), None))
    return _F[(i, j)]
def warp_err(i, j, A, B):
    fab, _ = flows(i, j, A, B); wb = remap(pm(B), fab, 1, +1)
    m = (A[..., 3] > .1) | (B[..., 3] > .1)
    return float(np.abs(wb - pm(A))[m].mean() * 100) if m.any() else 0.
def inter(i, j, A, B, t):
    fab, fba = flows(i, j, A, B)
    return unpm((1 - t) * remap(pm(A), fab, t) + t * remap(pm(B), fba, 1 - t))

class Sheet:
    def __init__(s, path, cols, n, cw=None, ch=None, rows=None):
        im = np.array(Image.open(path).convert('RGBA')).astype(np.float32) / 255
        rows = rows or -(-n // cols); s.cw = cw or im.shape[1] // cols; s.ch = ch or im.shape[0] // rows
        s.c = [im[(k // cols) * s.ch:(k // cols + 1) * s.ch, (k % cols) * s.cw:(k % cols + 1) * s.cw] for k in range(n)]
        s.out = []; s.log = []
    def add(s, a): s.out.append(a); return len(s.out) - 1
    def tween(s, i, j, k):
        """k-1 cadre între sursa i și j (sau None dacă ar ieși fantome)."""
        if i == j: return None
        e = warp_err(i, j, s.c[i], s.c[j])
        if e > ERR_MAX: s.log.append(f'{i}->{j} err {e:.1f}: fără intermediar'); return None
        return [inter(i, j, s.c[i], s.c[j], q / k) for q in range(1, k)]
    def loop(s, frames, k=3, emax=12):
        """buclă ×k; dacă o trecere are fantome (err > emax), bucla rămâne ca în original (k=1) – un cadru ținut ar sacada."""
        errs = [warp_err(i, frames[(n + 1) % len(frames)], s.c[i], s.c[frames[(n + 1) % len(frames)]]) for n, i in enumerate(frames)]
        if max(errs) > emax: s.log.append(f'buclă {frames[0]}-{frames[-1]}: err max {max(errs):.1f} → originală'); k = 1
        r = []
        for n, i in enumerate(frames):
            r.append(s.add(s.c[i])); j = frames[(n + 1) % len(frames)]
            if k > 1: r += [s.add(inter(i, j, s.c[i], s.c[j], q / k)) for q in range(1, k)]
        s.k = k; return r
    def once(s, frames, ds, k=2, clean=()):
        """clean = pozițiile din secvență după care NU se pun intermediare (lovitura). Întoarce (cadre noi, ds noi, harta poz. veche → nouă)."""
        r, nd, mp = [], [], {}
        for n, i in enumerate(frames):
            mp[n] = len(r); last = n == len(frames) - 1
            tw = None if (last or n in clean) else s.tween(i, frames[n + 1], k)
            if tw:
                r.append(s.add(s.c[i])); nd.append(ds[n] / k)
                for a in tw: r.append(s.add(a)); nd.append(ds[n] / k)
            else: r.append(s.add(s.c[i])); nd.append(ds[n])
        return r, [round(x, 4) for x in nd], mp
    def save(s, path, cols, scale=1.0):
        cw, ch = round(s.cw * scale), round(s.ch * scale); n = len(s.out); rows = -(-n // cols)
        sh = Image.new('RGBA', (cols * cw, rows * ch), (0, 0, 0, 0))
        for k, a in enumerate(s.out):
            im = Image.fromarray((a * 255).astype(np.uint8), 'RGBA')
            if scale != 1: im = im.resize((cw, ch), Image.LANCZOS)
            sh.paste(im, ((k % cols) * cw, (k // cols) * ch))
        sh.save(path, quality=88, method=6); return sh.size

def pet(n):
    F = {1: 'pet1_f1', 2: 'pet2_f2', 3: 'pet3_f3', 4: 'pet4_f4'}[n]
    S = Sheet(f'assets/{F}.webp', 8, 32)
    A0 = {'idle': list(range(8)), 'walk': list(range(8, 16)), 'attack': list(range(16, 24)), 'skill': list(range(24, 32))}
    D0 = {'idle': .14, 'walk': .07, 'attack': .07, 'skill': .11}
    A, D = {}, {}
    for a in ('idle', 'walk'): A[a] = S.loop(A0[a]); D[a] = round(D0[a] / S.k, 4)
    hit, skf = 3, 4
    for a, h in (('attack', 3), ('skill', 4)):
        fr = A0[a]; ok = [warp_err(fr[p], fr[p + 1], S.c[fr[p]], S.c[fr[p + 1]]) <= ERR_MAX for p in range(7)]
        if sum(ok) < 5: A[a] = [S.add(S.c[i]) for i in fr]; D[a] = D0[a]; S.log.append(f'{a}: originală ({sum(ok)}/7 treceri bune)'); hp = h
        else:
            L = []
            for p, i in enumerate(fr):
                if p == h: hp = len(L)
                L.append(S.add(S.c[i]))
                if p < 7: L.append(S.add(inter(i, fr[p + 1], S.c[i], S.c[fr[p + 1]], .5)) if ok[p] else L[-1])
            A[a] = L; D[a] = round(D0[a] / 2, 4)
        if a == 'attack': hit = hp
        else: skf = hp
    meta = {'sheet': f'assets/{F}_s.webp', 'cols': 10, 'nf': len(S.out), 'A': {**A, 'hit': hit, 'sk': skf}, 'D': D}
    meta['size'] = S.save(meta['sheet'], 10); return meta, S.log

def drone(n):
    F = DR[n]; S = Sheet(f'assets/drone_f{n}.webp', 8, 16, F['fw'], F['fh'])
    idle = S.loop(list(range(8))); base = len(S.out); shot = None
    for p, i in enumerate(range(8, 16)):   # atacul continuu în foaie (F.atk.a + i), pas egal: cadrul dublat unde lipsește intermediarul
        if p == 3: shot = len(S.out) - base
        S.add(S.c[i])
        if p < 7: tw = S.tween(i, i + 1, 2); S.add(tw[0] if tw else S.c[i])
    seq = list(range(base, len(S.out)))
    meta = {'sheet': f'assets/drone_f{n}_s.webp', 'cols': 8, 'nf': len(S.out), 'idle': len(idle), 'atk': {'a': base, 'n': len(seq), 'shot': shot},
            'ti': round(.11 / 3, 4), 'ta': .0325}
    meta['size'] = S.save(meta['sheet'], 8); return meta, S.log
DR = {1: {'fw': 336, 'fh': 244}, 2: {'fw': 354, 'fh': 317}, 3: {'fw': 359, 'fh': 336}, 4: {'fw': 388, 'fh': 411}}

def boss():
    S = Sheet('assets/mon_boss1.webp', 8, 32, rows=4)
    def mdur(n, d, hit, heavy):   # aceleași timpuri ca monDur() din joc
        T = max(0, hit - 2); r = []
        for i in range(n):
            r.append(d * (3.4 if heavy else 2.6) if i == T else d * .55 if T < i < hit else d * 1.8 if i == hit else d * 1.05 if i > hit else d)
        return r
    an = {}
    walk = S.loop(list(range(8))); an['walk'] = {'f': walk, 'd': round(.12 / 3, 4), 'loop': True}
    i0 = S.add(S.c[8]); an['idle'] = {'f': [i0], 'd': 1, 'loop': True}
    f, ds, mp = S.once(list(range(8, 16)), mdur(8, .1, 4, False), 2, clean=(2, 3)); an['attack'] = {'f': f, 'd': .1, 'ds': ds, 'hit': mp[4]}
    sm = [16, 17, 18, 19, 19, 20, 21, 22, 23]
    f, ds, mp = S.once(sm, mdur(9, .14, 6, True), 2, clean=(4, 5)); an['smash'] = {'f': f, 'd': .14, 'ds': ds, 'hit': mp[6]}
    f, ds, mp = S.once([24, 25], [.1, .1], 2); an['hurt'] = {'f': f, 'd': .1, 'ds': ds}
    f, ds, mp = S.once(list(range(26, 32)), [.13] * 6, 2); an['die'] = {'f': f, 'd': .13, 'ds': ds}
    meta = {'sheet': 'assets/mon_boss1_s.webp', 'cols': 8, 'rows': -(-len(S.out) // 8), 'anim': an}
    meta['size'] = S.save(meta['sheet'], 8, .8); return meta, S.log

if __name__ == '__main__':
    w = sys.argv[1]
    m, log = pet(int(w[3:])) if w.startswith('pet') else drone(int(w[5:])) if w.startswith('drone') else boss()
    print(json.dumps(m)); print(w, 'cadre:', m.get('nf', ''), 'foaie', m['size'], *log, sep='\n  ', file=sys.stderr)
