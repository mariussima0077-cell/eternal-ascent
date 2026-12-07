#!/usr/bin/env python3
"""Taie marginile goale din TOATE celulele unei foi de cadre (aceeași tăietură pentru toate → animația nu se mișcă)
(Marius, 7 dec 2026: lag la trecerea între etape). O foaie mai mică = mai puțină memorie decodată → telefonul nu mai
aruncă și re-decodează eroul (hero_b1: 59 MB decodați, ~150 ms de decodare pe PC, mult mai mult pe telefon).

Folosire:
  python3 tools/trim_sheet.py SHEET COLS ROWS [--out OUT] [--pad 4] [--check]
Tipărește tăietura (x0,y0,w,h în pixeli din celula veche) și noul `box` de pus în cod:
  box_nou = {x: b.x + b.w*x0/CW, y: b.y + b.h*y0/CH, w: b.w*w/CW, h: b.h*h/CH}
Originalul nu se schimbă (se scrie OUT).
"""
import sys, json, argparse
import numpy as np
from PIL import Image

ap = argparse.ArgumentParser()
ap.add_argument('sheet'); ap.add_argument('cols', type=int); ap.add_argument('rows', type=int)
ap.add_argument('--out'); ap.add_argument('--pad', type=int, default=4); ap.add_argument('--check', action='store_true')
ap.add_argument('--q', type=int, default=92)
A = ap.parse_args()

im = Image.open(A.sheet).convert('RGBA'); a = np.array(im)
H, W = a.shape[:2]; CW, CH = W // A.cols, H // A.rows
al = a[..., 3] > 6
x0, y0, x1, y1 = CW, CH, 0, 0
for r in range(A.rows):
    for c in range(A.cols):
        m = al[r * CH:(r + 1) * CH, c * CW:(c + 1) * CW]
        if not m.any(): continue
        ys, xs = np.nonzero(m)
        x0, y0, x1, y1 = min(x0, xs.min()), min(y0, ys.min()), max(x1, xs.max()), max(y1, ys.max())
x0 = max(0, x0 - A.pad); y0 = max(0, y0 - A.pad); x1 = min(CW - 1, x1 + A.pad); y1 = min(CH - 1, y1 + A.pad)
w, h = x1 - x0 + 1, y1 - y0 + 1
out = Image.new('RGBA', (A.cols * w, A.rows * h), (0, 0, 0, 0))
for r in range(A.rows):
    for c in range(A.cols):
        cell = im.crop((c * CW + x0, r * CH + y0, c * CW + x0 + w, r * CH + y0 + h))
        out.paste(cell, (c * w, r * h))
# verificare: fiecare pixel vizibil din original e în foaia nouă (nimic tăiat)
lost = 0
for r in range(A.rows):
    for c in range(A.cols):
        m = al[r * CH:(r + 1) * CH, c * CW:(c + 1) * CW].copy(); m[y0:y0 + h, x0:x0 + w] = False; lost += int(m.sum())
if A.out: out.save(A.out, quality=A.q, method=6)
mb0, mb1 = W * H * 4 / 1e6, out.size[0] * out.size[1] * 4 / 1e6
print(json.dumps({'cell': [CW, CH], 'crop': [int(x0), int(y0), int(w), int(h)], 'size': list(out.size),
                  'MB_decoded': [round(mb0, 1), round(mb1, 1)], 'lost_px': lost,
                  'fx': [round(x0 / CW, 5), round(y0 / CH, 5), round(w / CW, 5), round(h / CH, 5)]}))
