# Planșe ChatGPT unde cadrele se ating (sabia/efectul intră în celula vecină): fiecare bucată (componentă conexă)
# merge în celula unde îi cade centrul, apoi celulele se depărtează (W/cols → NEW px). Ieșire: planșă mai lată, pentru cut_free grid.
# python3 tools/respace.py <in.png> <out.png> [cols=4] [rows=2] [new_cell=600]
import sys, numpy as np
from PIL import Image
from scipy import ndimage
sys.path.insert(0, 'tools'); from cut_free import key
src, dst = sys.argv[1], sys.argv[2]
cols = int(sys.argv[3]) if len(sys.argv) > 3 else 4; rows = int(sys.argv[4]) if len(sys.argv) > 4 else 2
NEW = int(sys.argv[5]) if len(sys.argv) > 5 else 600
im = np.array(Image.open(src).convert('RGB')); a = key(src)[..., 3] > 40
H, W = a.shape; cw = W / cols
out = np.zeros((H, NEW * cols, 3), np.uint8); out[...] = (0, 255, 0)
for r in range(rows):
    y0, y1 = r * H // rows, (r + 1) * H // rows
    lab, n = ndimage.label(a[y0:y1], np.ones((3, 3)))
    if n == 0: continue
    cents = ndimage.center_of_mass(a[y0:y1], lab, range(1, n + 1)); sizes = ndimage.sum(a[y0:y1], lab, range(1, n + 1))
    for k, ((cy, cx), s) in enumerate(zip(cents, sizes), 1):
        if s < 30: continue
        c = min(cols - 1, int(cx // cw)); sh = int(round(c * (NEW - cw)))
        ys, xs = np.where(lab == k)
        # fără margine verde lată: ia și 2 px de halo
        m = ndimage.binary_dilation(lab == k, iterations=2); ys, xs = np.where(m)
        out[ys + y0, xs + sh] = im[ys + y0, xs]
Image.fromarray(out).save(dst); print('ok', out.shape)
