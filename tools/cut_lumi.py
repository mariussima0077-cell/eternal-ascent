# Lumi (petul de suport): #SP2 idle + #SP3 atac (fond verde, 4×2 de 384×512) → assets/sp_lumi.webp (16 cadre pe un rând, aceeași cutie)
# #SP4 star orb (fond negru) → assets/fx_star.webp (4×2: 0-3 zborul, 4-7 impactul)
import os
import numpy as np
from PIL import Image
from scipy import ndimage
R = os.path.join(os.path.dirname(os.path.abspath(__file__)), '..')
def key(cell):
    a = cell.astype(np.float32); r, g, b = a[..., 0], a[..., 1], a[..., 2]
    m = np.maximum(r, b); k = g - m
    al = np.clip((90 - k) / 60, 0, 1)
    lab, _ = ndimage.label(k > 30)
    edge = set(np.unique(np.concatenate([lab[0], lab[-1], lab[:, 0], lab[:, -1]]))) - {0}
    pure = (r < 50) & (b < 50) & (g > 215)
    for i in range(1, lab.max() + 1):
        if i not in edge and pure[lab == i].mean() > .6: edge.add(i)
    bg = ndimage.binary_dilation(np.isin(lab, list(edge)), iterations=2) & (k > 10)
    al = np.where(bg, al, 1.0); g2 = np.where((k > 0) & bg, np.minimum(g, m + 8), g)
    return np.dstack([r, g2, b, al * 255]).clip(0, 255).astype(np.uint8)
cells = []
for src in ['SP2_lumi_idle.png', 'SP3_lumi_attack.png']:
    a = np.array(Image.open(os.path.join(R, 'art', 'sp', src)).convert('RGB')); H, W = a.shape[:2]; cw, ch = W // 4, H // 2
    rows = []
    for r in range(2):
        for c in range(4): rows.append(key(a[r * ch:(r + 1) * ch, c * cw:(c + 1) * cw]))
    # aliniază fiecare planșă după centrul corpului din cadrul 1 (ca idle și atacul să stea în același loc)
    ys, xs = np.where(rows[0][..., 3] > 128); cy, cx = ys.mean(), xs.mean()
    for f in rows:
        o = np.zeros((560, 440, 4), np.uint8); dy, dx = int(280 - cy), int(200 - cx)
        h, w = f.shape[:2]; y0, x0 = max(0, dy), max(0, dx); y1, x1 = min(560, dy + h), min(440, dx + w)
        o[y0:y1, x0:x1] = f[y0 - dy:y1 - dy, x0 - dx:x1 - dx]; cells.append(o)
al = np.max([c[..., 3] for c in cells], axis=0); ys, xs = np.where(al > 30)
y0, y1, x0, x1 = ys.min() - 4, ys.max() + 5, xs.min() - 4, xs.max() + 5
FW, FH = x1 - x0, y1 - y0; sc = 200 / FH; fw, fh = round(FW * sc), 200
strip = Image.new('RGBA', (fw * 16, fh))
for i, c in enumerate(cells): strip.paste(Image.fromarray(c[y0:y1, x0:x1]).resize((fw, fh), Image.LANCZOS), (i * fw, 0))
strip.save(os.path.join(R, 'assets', 'sp_lumi.webp'), quality=90, method=6)
print('sp_lumi', fw, fh, 'aspect', round(fw / fh, 4))
# STAR ORB
a = np.array(Image.open(os.path.join(R, 'art', 'sp', 'SP4_star_orb.png')).convert('RGB')).astype(np.float32); H, W = a.shape[:2]; cw, ch = W // 4, H // 2
yy, xx = np.mgrid[0:ch, 0:cw]; fade = np.clip(np.minimum.reduce([yy, xx, ch - 1 - yy, cw - 1 - xx]) / 20, 0, 1)
out = Image.new('RGBA', (4 * 192, 2 * 256))
for r in range(2):
    for c in range(4):
        cell = a[r * ch:(r + 1) * ch, c * cw:(c + 1) * cw] * fade[..., None]; mx = cell.max(axis=2)
        alp = np.clip((mx - 10) * 1.12, 0, 255); rgb = np.where(mx[..., None] > 0, cell / np.maximum(mx[..., None], 1) * 255, 0)
        out.paste(Image.fromarray(np.dstack([rgb, alp]).clip(0, 255).astype(np.uint8), 'RGBA').resize((192, 256), Image.LANCZOS), (c * 192, r * 256))
out.save(os.path.join(R, 'assets', 'fx_star.webp'), quality=88, method=6); print('fx_star ok')
