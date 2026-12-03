# Taie planșele noi (v0.244) – obiecte separate pe verde (#SE1, #DP1, #EG1, #EG5) și foi de efecte pe negru (#DP2, #DP3, #EG4).
# Folosire: python3 tools/cut_newsets.py green SRC.png OUTDIR prefix N [size]   → OUTDIR/prefix_1..N.webp (pătrate, centrate)
#           python3 tools/cut_newsets.py black SRC.png OUT.webp cols rows scale   → foaia întreagă (cadre în grilă), micșorată
import sys, os, numpy as np
from PIL import Image
from scipy import ndimage
mode = sys.argv[1]
if mode == 'green':
    src, out, pre, n = sys.argv[2], sys.argv[3], sys.argv[4], int(sys.argv[5]); size = int(sys.argv[6]) if len(sys.argv) > 6 else 256
    im = np.array(Image.open(src).convert('RGB')).astype(np.int16)
    r, g, b = im[..., 0], im[..., 1], im[..., 2]
    green = g - np.maximum(r, b)
    a = np.clip(255 - (green - 40) * 4, 0, 255).astype(np.uint8)
    rgb = im.copy(); rgb[..., 1] = np.where(green > 0, np.maximum(r, b), g)
    rgba = np.dstack([np.clip(rgb, 0, 255).astype(np.uint8), a])
    m = ndimage.binary_dilation(a > 60, iterations=12)
    lab, k = ndimage.label(m); objs = ndimage.find_objects(lab)
    boxes = sorted([(s[0].stop - s[0].start) * (s[1].stop - s[1].start), s] for s in objs)[::-1][:n]
    boxes = [s for _, s in boxes]
    H = a.shape[0]; boxes.sort(key=lambda s: (round(((s[0].start + s[0].stop) / 2) / (H / 3)), (s[1].start + s[1].stop) / 2))
    os.makedirs(out, exist_ok=True)
    for i, s in enumerate(boxes):
        y0, y1, x0, x1 = s[0].start, s[0].stop, s[1].start, s[1].stop
        cell = rgba[y0:y1, x0:x1].copy()
        cell[..., 3] = np.where(lab[y0:y1, x0:x1] == lab[(y0 + y1) // 2, (x0 + x1) // 2] if False else True, cell[..., 3], 0)
        ys, xs = np.where(cell[..., 3] > 30); cell = cell[ys.min():ys.max() + 1, xs.min():xs.max() + 1]
        h, w = cell.shape[:2]; S = int(max(h, w) * 1.06)
        c = Image.new('RGBA', (S, S), (0, 0, 0, 0)); c.paste(Image.fromarray(cell), ((S - w) // 2, (S - h) // 2))
        c = c.resize((size, size), Image.LANCZOS); c.save(f'{out}/{pre}_{i + 1}.webp', quality=90, method=6)
        print(i + 1, (x0, y0, x1, y1))
else:
    src, out, cols, rows, sc = sys.argv[2], sys.argv[3], int(sys.argv[4]), int(sys.argv[5]), float(sys.argv[6])
    im = Image.open(src).convert('RGB'); W, H = im.size
    im = im.resize((int(W * sc) // cols * cols, int(H * sc) // rows * rows), Image.LANCZOS)
    a = np.array(im).astype(np.int16); a[a.max(axis=2) < 14] = 0   # negru curat (screen)
    Image.fromarray(a.astype(np.uint8)).save(out, quality=88, method=6); print(out, im.size)
