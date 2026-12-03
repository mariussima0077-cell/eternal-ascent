"""Awakening (v0.260): unde stau aripile pe fiecare cadru al eroului = după PĂRUL argintiu (cea mai compactă pată albă-gri).
Folosire: python3 tools/aw_anchor.py assets/hero_f1.webp 8 9 [preview.png]  → JSON {frame: [x, y]} (proporții din celulă) pe stdout."""
import sys, json
from PIL import Image, ImageDraw
import numpy as np
from scipy import ndimage
src, cols, rows = sys.argv[1], int(sys.argv[2]), int(sys.argv[3])
im = Image.open(src).convert('RGBA'); A = np.asarray(im).astype(np.int16)
CW, CH = im.size[0] // cols, im.size[1] // rows
res = {}; cand = {}
for k in range(cols * rows):
    r, c = divmod(k, cols); cell = A[r*CH:(r+1)*CH, c*CW:(c+1)*CW]
    R, G, B, a = cell[..., 0], cell[..., 1], cell[..., 2], cell[..., 3]
    mx = np.maximum(np.maximum(R, G), B); mn = np.minimum(np.minimum(R, G), B)
    hair = (a > 200) & (mx > 150) & (mx - mn < 40)
    hair = ndimage.binary_opening(hair, iterations=2)          # scoate liniile subțiri (urma sabiei)
    lab, n = ndimage.label(hair); L = []
    for i in range(1, n + 1):
        ys, xs = np.nonzero(lab == i); area = len(xs)
        if area < 60: continue
        bw, bh = xs.max() - xs.min() + 1, ys.max() - ys.min() + 1
        L.append((area * (area / (bw * bh)), xs.mean() / CW, ys.max() / CH))
    cand[k] = L
# a doua trecere: pe fiecare rând (o animație), pata cea mai apropiată de mediana rândului (părul nu sare, urma sabiei da)
for r in range(rows):
    tops = [max(cand[r*cols+c])[1:] for c in range(cols) if cand[r*cols+c]]
    if not tops: continue
    mxx = float(np.median([t[0] for t in tops])); myy = float(np.median([t[1] for t in tops]))
    for c in range(cols):
        k = r*cols + c; L = cand[k]
        if not L: continue
        bestS = max(x[0] for x in L)
        pick = min(L, key=lambda x: ((x[1]-mxx)**2 + (x[2]-myy)**2) ** .5 - .08 * (x[0] / bestS))
        res[k] = [round(pick[1], 4), round(pick[2], 4)]
print(json.dumps(res))
if len(sys.argv) > 4:
    pv = im.copy(); d = ImageDraw.Draw(pv)
    for k, (x, y) in res.items():
        r, c = divmod(int(k), cols); X, Y = c*CW + x*CW, r*CH + y*CH; d.ellipse((X-8, Y-8, X+8, Y+8), outline=(255, 0, 255, 255), width=4)
    pv.resize((pv.size[0]//3, pv.size[1]//3)).save(sys.argv[4])
