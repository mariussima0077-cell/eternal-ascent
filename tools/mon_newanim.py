#!/usr/bin/env python3
"""Animație NOUĂ de monstru din planșa 4×4 a lui Marius (#MV…, 7 dec 2026: „monștrii care au pierdut claritate la 60 fps”).
  python3 tools/mon_newanim.py goblin walk art/sheets/MV1_goblin_walk_16.png            (walk: --anchor head)
  python3 tools/mon_newanim.py goblin attack art/sheets/MV2_goblin_attack_16.png --hit 8  (impactul = cadrul 8 din planșă)
Pași: sheet_anim.py (tăiere + aliniere) → aceeași mărime ca monstrul din joc (SIFT față de cadrul HD vechi, apoi fixscale între cadre)
→ celule 480×400 cu tălpile / centrul ca în HD → originalul HD + cadrele noi = art/mon_hd/mon_<t>_v2.webp (originalul NU se atinge)
→ art/mon_src.json (ENEMY de dinainte de 60 fps, sursa) actualizat → smooth60_mon.build (60 fps, 0,7×, trim) → art/mon60.json → apply_mon60.py."""
import sys, os, json, glob, subprocess, argparse, numpy as np
from PIL import Image
T0 = os.path.dirname(os.path.abspath(__file__)); R = os.path.dirname(T0); sys.path.insert(0, T0); os.chdir(R)
import build_companions2 as B, smooth60_mon as SM
ap = argparse.ArgumentParser(); ap.add_argument('typ'); ap.add_argument('anim'); ap.add_argument('sheet')
ap.add_argument('--hit', type=int, default=8); ap.add_argument('--order'); ap.add_argument('--anchor')
ap.add_argument('--dry', action='store_true')
a = ap.parse_args()
E = json.load(open('art/mon_src.json')); T = E[a.typ]
src = T.get('src') or f'art/mon_hd/mon_{a.typ}.webp'
hd = Image.open(src).convert('RGBA'); g = T['grid']; CW, CH = hd.width // g['cols'], hd.height // g['rows']
cell = lambda i: np.array(hd.crop(((i % g['cols']) * CW, (i // g['cols']) * CH, (i % g['cols'] + 1) * CW, (i // g['cols'] + 1) * CH))).astype(np.float32) / 255
old = T['anim'][a.anim]['f']; ref = cell(old[0])
anchor = a.anchor or ('head' if a.anim == 'walk' else 'foot')
out = f'/tmp/mna/{a.typ}_{a.anim}'
cmd = ['python3', 'tools/sheet_anim.py', a.sheet, '--name', f'{a.typ}_{a.anim}', '--out', out, '--anchor', anchor, '--loops', '1']
if a.order: cmd += ['--order', a.order]
subprocess.run(cmd, check=True, capture_output=True)
fr = [np.array(Image.open(f).convert('RGBA')).astype(np.float32) / 255 for f in sorted(glob.glob(out + '/f/*.png'))]
# 1) scara față de monstrul din joc (SIFT pe cadrul vechi 1 vs cadrul nou 1; rezervă: înălțimea)
s, n = B.frame_scale(B._feat(ref), fr[0])
rb, nb = B.box(ref), B.box(fr[0])
if not s or n < 12: s = (nb[3] - nb[1]) / (rb[3] - rb[1]); print(f'  scară după înălțime {s:.3f}')
else: print(f'  scară SIFT {s:.3f} ({n} puncte)')
k = 1 / s
def place(f, k, dx, dy):
    im = Image.fromarray((f * 255).astype(np.uint8), 'RGBA'); im = im.resize((round(im.width * k), round(im.height * k)), Image.LANCZOS)
    cv = Image.new('RGBA', (CW, CH), (0, 0, 0, 0)); cv.alpha_composite(im, (round(dx), round(dy))) if dx >= 0 and dy >= 0 else cv.paste(im, (round(dx), round(dy)), im)
    return np.array(cv).astype(np.float32) / 255
# tălpile: cea mai de jos linie din cadrele vechi ale animației; centrul pe orizontală: cadrul vechi 1
foot = max(B.box(cell(i))[3] for i in old); rcx = (rb[0] + rb[2]) / 2
nfoot = max(B.box(f)[3] for f in fr); ncx = (nb[0] + nb[2]) / 2
cells = [place(f, k, rcx - ncx * k, foot - nfoot * k) for f in fr]
cells = B.fixscale(cells, cells[0], f'{a.typ}_{a.anim}')
for c in cells:
    b = B.box(c); assert b[0] > 0 and b[2] < CW - 1 and b[1] > 0, f'cadru ieșit din celulă {b}'
# 2) HD + cadrele noi (8 coloane)
n0 = T.setdefault('n0', g['cols'] * g['rows'])   # câte cadre are originalul HD
cols = g['cols']; prev = T['anim'][a.anim]['f']
if prev[0] >= n0 and len(prev) == len(cells): nold = prev[0]; tot = max(g['cols'] * g['rows'], nold + len(cells))   # refacere: aceleași locuri
else: nold = g['cols'] * g['rows']; tot = nold + len(cells)
rows = -(-tot // cols)
sheet = Image.new('RGBA', (cols * CW, rows * CH), (0, 0, 0, 0)); sheet.paste(hd, (0, 0))
for j, c in enumerate(cells):
    q = nold + j; sheet.paste(Image.new('RGBA', (CW, CH), (0, 0, 0, 0)), ((q % cols) * CW, (q // cols) * CH)); sheet.paste(Image.fromarray((c * 255).astype(np.uint8), 'RGBA'), ((q % cols) * CW, (q // cols) * CH))
v2 = f'art/mon_hd/mon_{a.typ}_v2.webp'; sheet.save(v2, lossless=True)
A = T['anim'][a.anim]; dur = A['d'] * len(A['f']); nf = list(range(nold, nold + len(cells)))
if a.anim == 'walk' or A.get('loop'): A.update(f=nf, d=round(dur / len(nf), 4))
else: A.update(f=nf, d=round(dur / len(nf), 4), hit=a.hit - 1)
T.update(src=v2, grid=dict(g, rows=rows))
Image.fromarray(np.concatenate([np.concatenate([(c * 255).astype(np.uint8) for c in cells[r * 8:r * 8 + 8]], 1) for r in range(2)], 0)).save(f'/tmp/mna/{a.typ}_{a.anim}_cells.png')
if a.dry: print('dry ok'); sys.exit()
json.dump(E, open('art/mon_src.json', 'w'), indent=0)
m = SM.build(E, a.typ); M = json.load(open('art/mon60.json')); M[a.typ] = m; json.dump(M, open('art/mon60.json', 'w'), indent=0)
print(a.typ, m['info']['nf'], 'cadre', m['info']['cell'], 'MB', m['info']['MB'], *m['info']['log'], sep='  ')
