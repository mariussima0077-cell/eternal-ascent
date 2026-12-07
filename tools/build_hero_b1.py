"""Eroul ★1 basic (6 dec 2026): planșele #B2 idle, #B3b walk, #B4 attack → assets/hero_b1.webp (10×10 cadre, 384×320).
Cadrele intermediare (efect „60 fps”) sunt calculate aici cu optical flow (OpenCV DIS) – telefonul doar le afișează.

Pași:
  python3 tools/sheet_anim.py art/sheets/B2_hero_base_idle_16.png --name B2_hero_base_idle
  python3 tools/sheet_anim.py art/sheets/B3b_hero_base_walk_16.png --name B3b --anchor head
  python3 tools/sheet_anim.py art/sheets/B4_hero_base_attack_16.png --name B4_hero_base_attack --impact 9
  python3 tools/build_hero_b1.py            → assets/hero_b1.webp + JSON pentru HERO_SKINS (tipărit)

Poziția în celulă = aceeași ca eroul vechi (hero_f1.webp): tălpile pe y 373/400, capul pe x 235/480, înălțimea ×0.85,
deci `box` din HERO_SKINS rămâne același.
"""
import json, os, sys
import numpy as np, cv2
from PIL import Image

CW, CH, COLS, ROWS = 384, 320, 10, 12
SRC_BASE, SRC_HEAD = 360, 300           # în cadrele tăiate de sheet_anim (520×400)
DST_BASE, DST_HEAD = 373 / 400 * CH, 235 / 480 * CW
SC = 0.85 * CW / 480

def load(d, k): return np.array(Image.open(f'{d}/f/{k:02d}.png').convert('RGBA')).astype(np.float32) / 255

DIS = cv2.DISOpticalFlow_create(cv2.DISOPTICAL_FLOW_PRESET_MEDIUM)
def gray(a):   # personajul peste gri, ca fluxul să vadă și marginile
    rgb = a[..., :3] * a[..., 3:] + .5 * (1 - a[..., 3:])
    return cv2.cvtColor((rgb * 255).astype(np.uint8), cv2.COLOR_RGB2GRAY)
def warp(a, flow, t):
    h, w = flow.shape[:2]; gx, gy = np.meshgrid(np.arange(w), np.arange(h))
    mx = (gx - t * flow[..., 0]).astype(np.float32); my = (gy - t * flow[..., 1]).astype(np.float32)
    pm = np.dstack([a[..., :3] * a[..., 3:], a[..., 3:]])          # premultiplicat
    return cv2.remap(pm, mx, my, cv2.INTER_LINEAR, borderMode=cv2.BORDER_CONSTANT, borderValue=0)
_fc = {}
def inter(A, B, t, key):
    if t <= 1e-3: return np.dstack([A[..., :3] * A[..., 3:], A[..., 3:]])
    if t >= 1 - 1e-3: return np.dstack([B[..., :3] * B[..., 3:], B[..., 3:]])
    if key not in _fc:
        ga, gb = gray(A), gray(B); _fc[key] = (DIS.calc(ga, gb, None), DIS.calc(gb, ga, None))
    fab, fba = _fc[key]
    return (1 - t) * warp(A, fab, t) + t * warp(B, fba, 1 - t)

def warp_err(A, B):
    """cât de bine „vede” fluxul mișcarea A→B (%). > 8 = mișcare prea mare (ex. sabia întoarsă) → cadrul intermediar ar avea fantome."""
    f = DIS.calc(gray(A), gray(B), None); h, w = f.shape[:2]; gx, gy = np.meshgrid(np.arange(w), np.arange(h))
    pmB = np.dstack([B[..., :3] * B[..., 3:], B[..., 3:]]); pmA = np.dstack([A[..., :3] * A[..., 3:], A[..., 3:]])
    wb = cv2.remap(pmB, (gx + f[..., 0]).astype(np.float32), (gy + f[..., 1]).astype(np.float32), cv2.INTER_LINEAR)
    m = (A[..., 3] > .1) | (B[..., 3] > .1); return float(np.abs(wb - pmA)[m].mean() * 100)

def place(pm, dx=0):
    """premultiplicat 520×400 → celulă CW×CH RGBA (aceeași poziție ca eroul vechi)."""
    M = np.float32([[SC, 0, DST_HEAD - (SRC_HEAD - dx) * SC], [0, SC, DST_BASE - SRC_BASE * SC]])
    out = cv2.warpAffine(pm, M, (CW, CH), flags=cv2.INTER_AREA, borderValue=0)
    a = out[..., 3:]; rgb = np.where(a > 1e-4, out[..., :3] / np.maximum(a, 1e-4), 0)
    return Image.fromarray((np.dstack([np.clip(rgb, 0, 1), np.clip(a, 0, 1)]) * 255).astype(np.uint8), 'RGBA')

def resample(d, order, times, n_out, name):
    """buclă: n_out cadre la pași egali de timp pe cronologia (cadre sursă + durate) → mișcare cu ritmul ales."""
    fr = {k: load(d, k) for k in order}; T = sum(times); starts = np.cumsum([0] + times[:-1]); out = []
    for i in range(n_out):
        x = i * T / n_out; j = int(np.searchsorted(starts, x, 'right') - 1); t = (x - starts[j]) / times[j]
        a, b = order[j], order[(j + 1) % len(order)]
        out.append(place(inter(fr[a], fr[b], t, (name, a, b))))
    return out, T / n_out


def grid_cells(path, cols=4, rows=4):
    """#B5: celule EGALE (nu aliniate fiecare) – eroul cade pe jos, deci toate cadrele primesc aceeași mutare ca primul (camera fixă)."""
    src = np.array(Image.open(path).convert('RGB')).astype(np.float32)
    r, g, b = src[..., 0], src[..., 1], src[..., 2]; gk = g - np.maximum(r, b); al = np.clip(1 - (gk - 30) / 90, 0, 1)
    rgba = np.dstack([r, np.minimum(g, np.maximum(r, b)), b, al * 255]) / 255
    H, W = al.shape; ch, cw = H // rows, W // cols
    cells = [rgba[(k // cols) * ch:(k // cols + 1) * ch, (k % cols) * cw:(k % cols + 1) * cw].astype(np.float32) for k in range(cols * rows)]
    for c in cells:   # resturi din celula vecină (vârful unei săbii etc.): păstrăm doar bucățile mari
        n, lab, st, _ = cv2.connectedComponentsWithStats((c[..., 3] > .1).astype(np.uint8), 8)
        for q in range(1, n):
            if st[q, cv2.CC_STAT_AREA] < 400: c[lab == q] = 0
    a0 = cells[0][..., 3]; ys, xs = np.nonzero(a0 > .5); top = ys.min(); hx = xs[ys < top + 60].mean(); bt = ys.max()
    out = []
    for c in cells:   # în cadrul 520×400 al sheet_anim: capul cadrului 1 pe x 300, tălpile pe 360
        M = np.float32([[1, 0, 300 - hx], [0, 1, 360 - bt]])
        out.append(cv2.warpAffine(c, M, (520, 400), flags=cv2.INTER_LINEAR, borderValue=0))
    return out

def main():
    cells, meta = [], {}
    # IDLE: 16 cadre, respirație de 1,4 s (timp de joc) → 28 cadre
    idle, idleD = resample('/tmp/sheet_B2_hero_base_idle', list(range(1, 17)), [1.4 / 16] * 16, 28, 'idle')
    meta['idle'] = list(range(len(cells), len(cells) + len(idle))); meta['idleD'] = round(idleD, 4); cells += idle
    # WALK: #B3b cadrele 2-8,10-16 (1 și 9 erau dublate), ritmul după cât se schimbă poza, 0,75 s / 2 pași → 40 cadre
    order = list(range(2, 9)) + list(range(10, 17))
    tm = {2:.072,3:.084,4:.077,5:.068,6:.067,7:.061,8:.064,10:.071,11:.076,12:.072,13:.081,14:.079,15:.07,16:.067}
    tw = [tm[k] for k in order]; s = .75 / sum(tw); tw = [x * s for x in tw]
    walk, walkD = resample('/tmp/sheet_B3b', order, tw, 40, 'walk')
    meta['walk'] = list(range(len(cells), len(cells) + len(walk))); meta['walkD'] = round(walkD, 4); cells += walk
    # ATTACK: cadrele 1-16 + câte un cadru intermediar la pregătire (1→7) și la revenire (9→16); tăietura 7→8→9 rămâne curată
    d = '/tmp/sheet_B4_hero_base_attack'; fr = {k: load(d, k) for k in range(1, 17)}
    seq, ds, hit = [], [], None
    dur = {k: (.06 if k <= 6 else .035 if k <= 8 else .12 if k == 9 else .045) for k in range(1, 17)}
    for k in range(1, 17):
        split = (k <= 6 or 10 <= k <= 15) and warp_err(fr[k], fr[k + 1]) < 8   # 5→6 și 13→14: fără cadru intermediar (fantome)
        if k == 9: hit = len(seq)
        seq.append(place(inter(fr[k], fr[k], 0, None))); ds.append(dur[k] / (2 if split else 1))
        if split: seq.append(place(inter(fr[k], fr[k + 1], .5, ('atk', k, k + 1)))); ds.append(dur[k] / 2)
    meta['atk'] = [{'f': list(range(len(cells), len(cells) + len(seq))), 'hit': hit, 'd': .045, 'ds': [round(x, 4) for x in ds]}]
    cells += seq
    # HIT (#B5 cadrele 2-4) și KO (5-16, ultimul rămâne): intermediare doar unde fluxul nu face fantome, pas egal (cadrul ținut altfel)
    G = grid_cells('art/sheets/B5_hero_base_hit_ko_16.png')
    def even(idx, key):
        L = []
        for p, k in enumerate(idx):
            L.append(place(inter(G[k], G[k], 0, None)))
            if p < len(idx) - 1:
                nx = idx[p + 1]
                L.append(place(inter(G[k], G[nx], .5, (key, k, nx))) if warp_err(G[k], G[nx]) < 8 else L[-1])
        return L
    def put(L):   # cadrul ținut = același index (nu ocupă loc în foaie)
        ids, seen = [], {}
        for im in L:
            if id(im) not in seen: seen[id(im)] = len(cells); cells.append(im)
            ids.append(seen[id(im)])
        return ids
    meta['hurt'] = put(even([0, 1, 2, 3], 'hurt')); meta['hurtD'] = .045
    meta['ko'] = put(even(list(range(4, 16)), 'ko')); meta['koD'] = .045
    assert len(cells) <= COLS * ROWS, len(cells)
    sheet = Image.new('RGBA', (COLS * CW, ROWS * CH), (0, 0, 0, 0))
    for i, c in enumerate(cells): sheet.paste(c, ((i % COLS) * CW, (i // COLS) * CH))
    os.makedirs('assets', exist_ok=True); sheet.save('assets/hero_b1.webp', quality=88, method=6)
    os.makedirs('/tmp/hero_b1', exist_ok=True)
    for i, c in enumerate(cells): c.save(f'/tmp/hero_b1/{i:03d}.png')
    meta.update(sheet='assets/hero_b1.webp', cols=COLS, rows=ROWS)
    print(json.dumps(meta)); print(len(cells), 'cadre, atk', len(seq), 'hit', hit, 'sum ds', round(sum(ds), 3), file=sys.stderr)


def skill():
    """#B6 WHIRLWIND SLASH (skill-ul automat al eroului ★1) → assets/hero_b1_sk.webp; lovituri pe cadrele 8 și 12 din planșă.
    python3 tools/sheet_anim.py art/sheets/B6_hero_base_whirlwind_16.png --name B6 --impact 8  (întâi)"""
    d = '/tmp/sheet_B6'; fr = {k: load(d, k) for k in range(1, 17)}; dx = 16   # capul cadrului 1 pe x 284 → ca la idle (300)
    dur = {1: .07, 2: .07, 3: .08, 4: .08, 5: .08, 6: .04, 7: .04, 8: .12, 9: .05, 10: .07, 11: .035, 12: .14, 13: .07, 14: .07, 15: .06, 16: .06}
    clean = {6, 7, 10, 11}   # rotirea și lovitura în jos rămân curate
    cells, ds, hits = [], [], []
    for k in range(1, 17):
        if k in (8, 12): hits.append(len(cells))
        cells.append(place(inter(fr[k], fr[k], 0, None), dx))
        nx = k + 1
        if k < 16 and k not in clean and k not in (8, 12) and warp_err(fr[k], fr[nx]) < 8:
            ds.append(dur[k] / 2); cells.append(place(inter(fr[k], fr[nx], .5, ('sk', k, nx)), dx)); ds.append(dur[k] / 2)
        else: ds.append(dur[k])
    cols = 8; rows = -(-len(cells) // cols)
    sh = Image.new('RGBA', (cols * CW, rows * CH), (0, 0, 0, 0))
    for i, c in enumerate(cells): sh.paste(c, ((i % cols) * CW, (i // cols) * CH))
    sh.save('assets/hero_b1_sk.webp', quality=88, method=6)
    os.makedirs('/tmp/hero_b1_sk', exist_ok=True)
    for i, c in enumerate(cells): c.save(f'/tmp/hero_b1_sk/{i:03d}.png')
    print(json.dumps({'sheet': 'assets/hero_b1_sk.webp', 'frames': len(cells), 'cols': cols, 'rows': rows, 'fd': .06,
                      'ds': [round(x, 4) for x in ds], 'hit': hits[0], 'hits': hits}))
    print(len(cells), 'cadre skill, hits', hits, 'total', round(sum(ds), 3), file=sys.stderr)

if __name__ == '__main__': skill() if sys.argv[1:] == ['skill'] else main()
