# Cadrele unde efectul (raza, valul) iese din celulă: estompează marginea tăiată în loc de linie dreaptă.
# python3 tools/fade_edge.py <folder> [px=90] [L|R]
import sys, os, numpy as np
from PIL import Image
d = sys.argv[1]; px = int(sys.argv[2]) if len(sys.argv) > 2 else 90; side = sys.argv[3] if len(sys.argv) > 3 else 'L'
for f in sorted(os.listdir(d)):
    if not f.endswith('.png'): continue
    a = np.array(Image.open(f'{d}/{f}').convert('RGBA')).astype(np.float32)
    xs = np.where(a[..., 3].max(0) > 40)[0]
    if not len(xs): continue
    # margine tăiată = coloana de la capăt are multe puncte opace (linie dreaptă), nu un vârf subțire
    e = xs.min() if side == 'L' else xs.max(); c = e + 2 if side == 'L' else e - 2
    if (a[:, c, 3] > 120).sum() < 25: continue
    X = np.arange(a.shape[1]); r = np.clip((X - e) / px, 0, 1) if side == 'L' else np.clip((e - X) / px, 0, 1)
    a[..., 3] *= r[None, :] ** 1.5
    Image.fromarray(a.astype(np.uint8)).save(f'{d}/{f}'); print('fade', d, f, side, e)
