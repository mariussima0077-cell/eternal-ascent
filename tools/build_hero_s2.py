"""Eroul ★2 (noul Awakening, 7 dec 2026): planșele #C2 idle, #C3d walk, #C4 attack, #C5 hit/KO → assets/hero_s2.webp
și skill-ul #C6 CRIMSON WAVE → assets/hero_s2_sk.webp (+ unda #C6-FX → assets/fx_cwave.webp). Aceeași metodă / poziție ca ★1
(tools/build_hero_b1.py: celule 384×320, cadre intermediare optical flow = „60 fps”). Apoi tools/trim_sheet.py pe foaia mare.

Pași:
  python3 tools/sheet_anim.py art/sheets/C2_hero_s2_idle_16.png --name C2
  python3 tools/sheet_anim.py art/sheets/C3d_hero_s2_walk_16.png --name C3d --anchor head
  python3 tools/sheet_anim.py art/sheets/C4_hero_s2_attack_16.png --name C4 --impact 9
  python3 tools/sheet_anim.py art/sheets/C6_hero_s2_crimson_wave_16.png --name C6 --impact 9
  python3 tools/build_hero_s2.py          (foaia + JSON)
  python3 tools/build_hero_s2.py skill    (skill + JSON)
  python3 tools/build_hero_s2.py fx       (unda)
"""
import json, os, sys
import numpy as np
from PIL import Image
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import build_hero_b1 as B

def main():
    cells, meta = [], {}
    idle, idleD = B.resample('/tmp/sheet_C2', list(range(1, 17)), [1.4 / 16] * 16, 28, 's2idle')
    meta['idle'] = list(range(len(cells), len(cells) + len(idle))); meta['idleD'] = round(idleD, 4); cells += idle
    d = '/tmp/sheet_C3d'; fr = {k: B.load(d, k) for k in range(1, 17)}
    order = list(range(1, 17))
    df = [max(.8, float(np.abs(fr[k] - fr[k % 16 + 1]).mean() * 100)) for k in order]   # timp după cât se schimbă poza
    tw = [x / sum(df) * .8 for x in df]
    walk, walkD = B.resample(d, order, tw, 40, 's2walk')
    meta['walk'] = list(range(len(cells), len(cells) + len(walk))); meta['walkD'] = round(walkD, 4); cells += walk
    d = '/tmp/sheet_C4'; fr = {k: B.load(d, k) for k in range(1, 17)}
    seq, ds, hit = [], [], None
    dur = {k: (.06 if k <= 6 else .035 if k <= 8 else .12 if k == 9 else .045) for k in range(1, 17)}
    for k in range(1, 17):
        split = (k <= 6 or 10 <= k <= 15) and B.warp_err(fr[k], fr[k + 1]) < 8
        if k == 9: hit = len(seq)
        seq.append(B.place(B.inter(fr[k], fr[k], 0, None))); ds.append(dur[k] / (2 if split else 1))
        if split: seq.append(B.place(B.inter(fr[k], fr[k + 1], .5, ('s2atk', k, k + 1)))); ds.append(dur[k] / 2)
    meta['atk'] = [{'f': list(range(len(cells), len(cells) + len(seq))), 'hit': hit, 'd': .045, 'ds': [round(x, 4) for x in ds]}]
    cells += seq
    G = B.grid_cells('art/sheets/C5_hero_s2_hit_ko_16.png')
    # tools/fix_hero_scale.py: planșa #C5 e desenată ~3,5 % mai mare decât idle → ×0,966 în jurul tălpilor
    import build_companions2 as C2; r0 = B.load('/tmp/sheet_C2', 1); bb = C2.box(r0); G = [C2._rescale(g, 1 / 1.035, (bb[0] + bb[2]) / 2) for g in G]
    def even(idx, key):
        L = []
        for p, k in enumerate(idx):
            L.append(B.place(B.inter(G[k], G[k], 0, None)))
            if p < len(idx) - 1:
                nx = idx[p + 1]
                L.append(B.place(B.inter(G[k], G[nx], .5, (key, k, nx))) if B.warp_err(G[k], G[nx]) < 8 else L[-1])
        return L
    def put(L):
        ids, seen = [], {}
        for im in L:
            if id(im) not in seen: seen[id(im)] = len(cells); cells.append(im)
            ids.append(seen[id(im)])
        return ids
    meta['hurt'] = put(even([1, 2, 3], 's2hurt')); meta['hurtD'] = .05   # cadrul 1 din #C5 are sabia orizontală (≠ idle) → pornește de la 2
    meta['ko'] = put(even(list(range(4, 16)), 's2ko')); meta['koD'] = .045
    cols = 10; rows = -(-len(cells) // cols)
    sheet = Image.new('RGBA', (cols * B.CW, rows * B.CH), (0, 0, 0, 0))
    for i, c in enumerate(cells): sheet.paste(c, ((i % cols) * B.CW, (i // cols) * B.CH))
    sheet.save('/tmp/hero_s2_full.webp', quality=88, method=6)
    os.makedirs('/tmp/hero_s2', exist_ok=True)
    for i, c in enumerate(cells): c.save(f'/tmp/hero_s2/{i:03d}.png')
    meta.update(cols=cols, rows=rows); print(json.dumps(meta)); print(len(cells), 'cadre', file=sys.stderr)

def skill():
    """#C6 CRIMSON WAVE: încărcare 3-8, eliberare pe cadrul 9 (unda 1), unda 2 la ~0,15 s după (cadrul 10-11 ținut). Varianta A a lui Marius."""
    d = '/tmp/sheet_C6'; fr = {k: B.load(d, k) for k in range(1, 17)}
    dur = {1: .06, 2: .06, 3: .08, 4: .08, 5: .08, 6: .08, 7: .07, 8: .035, 9: .1, 10: .09, 11: .09, 12: .08, 13: .06, 14: .06, 15: .06, 16: .06}
    clean = {8}   # măturarea 8→9 rămâne curată (sabia trece din spate în față)
    cells, ds, hits = [], [], []
    for k in range(1, 17):
        if k in (9, 11): hits.append(len(cells))
        cells.append(B.place(B.inter(fr[k], fr[k], 0, None)))
        nx = k + 1
        if k < 16 and k not in clean and B.warp_err(fr[k], fr[nx]) < 8:
            ds.append(dur[k] / 2); cells.append(B.place(B.inter(fr[k], fr[nx], .5, ('s2sk', k, nx)))); ds.append(dur[k] / 2)
        else: ds.append(dur[k])
    cols = 8; rows = -(-len(cells) // cols)
    sh = Image.new('RGBA', (cols * B.CW, rows * B.CH), (0, 0, 0, 0))
    for i, c in enumerate(cells): sh.paste(c, ((i % cols) * B.CW, (i // cols) * B.CH))
    sh.save('/tmp/hero_s2_sk_full.webp', quality=88, method=6)
    print(json.dumps({'frames': len(cells), 'cols': cols, 'rows': rows, 'fd': .06, 'ds': [round(x, 4) for x in ds], 'hit': hits[0], 'hits': hits}))
    print(len(cells), 'cadre skill, hits', hits, 'total', round(sum(ds), 3), file=sys.stderr)

def fx():
    """#C6-FX: planșa 4×4 pe negru → RGBA (negrul = transparent, ca fx2) 256 px / celulă."""
    im = np.array(Image.open('art/sheets/C6FX_crimson_wave_16.png').convert('RGB')).astype(np.float32) / 255
    H, W = im.shape[:2]; ch, cw = H // 4, W // 4; out = Image.new('RGBA', (4 * 256, 4 * 256))
    for k in range(16):
        c = im[(k // 4) * ch:(k // 4 + 1) * ch, (k % 4) * cw:(k % 4 + 1) * cw]
        a = np.clip(c.max(axis=2) * 1.15, 0, 1); rgb = np.where(a[..., None] > 1e-3, np.clip(c / np.maximum(a[..., None], 1e-3), 0, 1), 0)
        t = Image.fromarray((np.dstack([rgb, a]) * 255).astype(np.uint8), 'RGBA').resize((256, 256), Image.LANCZOS)
        out.paste(t, ((k % 4) * 256, (k // 4) * 256))
    out.save('assets/fx_cwave.webp', quality=90, method=6); print('assets/fx_cwave.webp')

if __name__ == '__main__': {'skill': skill, 'fx': fx}.get((sys.argv[1:] or [''])[0], main)()
