# Taie o planșă ChatGPT (grilă cols×rows, fond verde #00FF00) în cadre transparente aliniate pe aceeași linie a picioarelor.
# Folosire: python3 tools/cut_sheet.py art/02_hero_idle.png art/hero/f1_idle 4 2
import sys, os
import numpy as np
from PIL import Image
src, out, cols, rows = sys.argv[1], sys.argv[2], int(sys.argv[3]), int(sys.argv[4])
im = np.array(Image.open(src).convert('RGB')).astype(np.int16)
r, g, b = im[..., 0], im[..., 1], im[..., 2]
green = (g - np.maximum(r, b))                       # cât de verde e pixelul
a = np.clip(255 - (green - 40) * 4, 0, 255).astype(np.uint8)   # verde → transparent, margini moi
rgb = im.copy()
spill = green > 0
rgb[..., 1] = np.where(spill, np.maximum(r, b), g)   # scoate tenta verde de pe margini
rgba = np.dstack([np.clip(rgb, 0, 255).astype(np.uint8), a])
H, W = a.shape; cw, ch = W // cols, H // rows
os.makedirs(out, exist_ok=True)
for i in range(cols * rows):
    cx, cy = (i % cols) * cw, (i // cols) * ch
    cell = rgba[cy:cy + ch, cx:cx + cw]
    m = cell[..., 3] > 40
    ys, xs = np.where(m)
    touch = [n for n, v in (('L', xs.min() <= 1), ('R', xs.max() >= cw - 2), ('T', ys.min() <= 1), ('B', ys.max() >= ch - 2)) if v]
    Image.fromarray(cell).save(f'{out}/{i}.png')
    print(i, 'bbox', xs.min(), ys.min(), xs.max(), ys.max(), 'atinge marginea:' + ''.join(touch) if touch else '')
