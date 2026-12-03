"""Awakening: taie planșa redesenată de ChatGPT și pune fiecare cadru EXACT peste cadrul vechi al eroului.
python3 tools/aw_reskin_cut.py nou.png art/ref/aw_v2/idle.jpg.json art/hero/f1_idle out_dir [n=8]
1) inversează transformarea din referință (celula 384x512 → cadrul 768x640 / 480x400);
2) potrivește silueta nouă pe cea veche (caută scară .88-1.12 și deplasare ±40 px, IoU pe măști micșorate) – ChatGPT nu pune
   personajul la pixel; 3) scoate verdele (cu despill). Ieșire: out_dir/0..n-1.png de aceeași mărime ca cadrele vechi."""
import sys, json, os
import numpy as np
from PIL import Image
from scipy import ndimage
src, refj, olddir, out = sys.argv[1:5]; n = int(sys.argv[5]) if len(sys.argv) > 5 else 8
R = json.load(open(refj)); os.makedirs(out, exist_ok=True)
S = Image.open(src).convert('RGBA'); SW, SH = S.size
kx, ky = SW / (R['CW'] * 4), SH / (R['CH'] * 2)            # dacă ChatGPT a dat altă mărime
def key(im):
    a = np.asarray(im).astype(np.float32); r, g, b = a[..., 0], a[..., 1], a[..., 2]; gd = g - np.maximum(r, b)
    al = np.clip(1 - (gd - 25) / 80, 0, 1); a[..., 1] = np.clip(np.where(gd > 0, g - gd * .85, g), 0, 255); a[..., 3] *= al
    return Image.fromarray(a.astype(np.uint8))
x0, y0, x1, y1 = R['crop']; s = R['s']; FW, FH = R['FW'], R['FH']
def mask(im, d=4):
    m = np.asarray(im.split()[3].resize((im.size[0] // d, im.size[1] // d))) > 60; return m
for k in range(n):
    c, r = k % 4, k // 4
    cell = S.crop((round(c * R['CW'] * kx), round(r * R['CH'] * ky), round((c + 1) * R['CW'] * kx), round((r + 1) * R['CH'] * ky))).resize((R['CW'], R['CH']), Image.LANCZOS)
    cell = key(cell)
    # păstrează doar bucățile mari (fără firimituri de la celulele vecine)
    A = np.asarray(cell).copy(); m = A[..., 3] > 40; lab, nn = ndimage.label(m)
    if nn:
        sz = ndimage.sum(m, lab, range(1, nn + 1)); keep = np.isin(lab, [i + 1 for i, v in enumerate(sz) if v >= max(80, sz.max() * .03)])
        A[..., 3] = np.where(keep, A[..., 3], 0); cell = Image.fromarray(A)
    # înapoi în coordonatele cadrului vechi: toată celula, scara 1/s, colțul celulei la (x0 - ox/s, y0 - oy/s)
    CWs, CHs = round(R['CW'] / s), round(R['CH'] / s); full = cell.resize((CWs, CHs), Image.LANCZOS)
    bx0, by0 = x0 - R['ox'] / s, y0 - R['oy'] / s
    old = Image.open(f'{olddir}/{k}.png').convert('RGBA'); mo = mask(old)
    ax, ay = x0 + (x1 - x0) / 2, y1          # scara se aplică față de picioare (jos-mijloc)
    def place(sc, dx, dy, q=Image.BILINEAR):
        P = full.resize((max(1, round(CWs * sc)), max(1, round(CHs * sc))), q)
        F = Image.new('RGBA', (FW, FH)); F.paste(P, (round(ax + (bx0 - ax) * sc + dx), round(ay + (by0 - ay) * sc + dy))); return F
    best = (-1, 1, 0, 0)
    for sc in (.9, .94, .97, 1, 1.03, 1.06, 1.1):
        for dx in range(-40, 41, 8):
            for dy in range(-32, 33, 8):
                mn = mask(place(sc, dx, dy)); v = (mn & mo).sum() / ((mn | mo).sum() or 1)
                if v > best[0]: best = (v, sc, dx, dy)
    for ddx in (-4, 0, 4):
        for ddy in (-4, 0, 4):
            v0, sc, dx, dy = best[0], best[1], best[2], best[3]
    iou, sc, dx, dy = best
    for ddx in (-4, 0, 4):
        for ddy in (-4, 0, 4):
            mn = mask(place(sc, dx + ddx, dy + ddy)); v = (mn & mo).sum() / ((mn | mo).sum() or 1)
            if v > iou: iou, best = v, (v, sc, dx + ddx, dy + ddy)
    _, sc, dx, dy = best; F = place(sc, dx, dy, Image.LANCZOS)
    F.save(f'{out}/{k}.png'); print(k, 'IoU %.2f' % iou, 'scale', sc, 'dx', dx, 'dy', dy)
