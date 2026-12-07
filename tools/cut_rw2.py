# #RW2 → assets/ui/ic_es|ic_rt|ic_gsc|ic_evt|ic_dve|ic_ac.webp (256x256, like ic_gem) – v0.287
import os
import numpy as np
from PIL import Image
R = os.path.join(os.path.dirname(os.path.abspath(__file__)), '..')
A = lambda *p: os.path.join(R, *p)
NAMES = ['ic_es', 'ic_rt', 'ic_gsc', 'ic_evt', 'ic_dve', 'ic_ac']   # sketch order: 2 rows of 3

def key(a):   # global green key (icons have no green): soft alpha + despill
    a = a.astype(np.float32); r, g, b = a[..., 0], a[..., 1], a[..., 2]; m = np.maximum(r, b); k = g - m
    al = np.clip((110 - k) / 80, 0, 1)
    g2 = np.where(k > -20, np.minimum(g, m - 4), g)   # despill the soft glows too
    return np.dstack([r, g2, b, al * 255]).clip(0, 255).astype(np.uint8)

src = np.array(Image.open(A('art', 'rw2', 'RW2_icons.png')).convert('RGB'))
H, W = src.shape[:2]
k = key(src)
for i, n in enumerate(NAMES):
    x0, y0 = (i % 3) * W // 3, (i // 3) * H // 2
    c = k[y0:y0 + H // 2, x0:x0 + W // 3]
    ys, xs = np.where(c[..., 3] > 24)
    c = c[ys.min():ys.max() + 1, xs.min():xs.max() + 1]
    s = max(c.shape[:2]); pad = int(s * .04); S = s + 2 * pad
    sq = np.zeros((S, S, 4), np.uint8)
    oy, ox = (S - c.shape[0]) // 2, (S - c.shape[1]) // 2
    sq[oy:oy + c.shape[0], ox:ox + c.shape[1]] = c
    Image.fromarray(sq, 'RGBA').resize((256, 256), Image.LANCZOS).save(A('assets', 'ui', n + '.webp'), quality=90, method=6)
    print(n, c.shape[1], 'x', c.shape[0])
