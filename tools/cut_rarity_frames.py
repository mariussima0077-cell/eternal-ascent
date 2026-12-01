# #G1: taie cele 8 rame de grad -> assets/ui/fr_0..6.webp (Normal..Transcendent) + fr_e.webp (slot gol)
# Gaura din mijloc a fiecărei rame e pusă mereu la 22%-78% din poză (256x256), ca iconița să stea la fel în toate.
import numpy as np
from PIL import Image
from scipy import ndimage
src = np.array(Image.open('art/gear/G1_rarity_frames.png').convert('RGB')).astype(np.int16)
H, W = src.shape[:2]; cw, ch = W // 4, H // 2
r, g, b = src[..., 0], src[..., 1], src[..., 2]
green = g - np.maximum(r, b)
alpha = np.clip(255 - (green - 40) * 4, 0, 255).astype(np.uint8)
rgb = src.copy(); rgb[..., 1] = np.where(green > 0, np.maximum(r, b), g)
rgba = np.dstack([np.clip(rgb, 0, 255).astype(np.uint8), alpha])
names = ['fr_0', 'fr_1', 'fr_2', 'fr_3', 'fr_4', 'fr_5', 'fr_6', 'fr_e']
S, A, B = 256, .22, .78
for i, n in enumerate(names):
    x0, y0 = (i % 4) * cw, (i // 4) * ch
    cell = alpha[y0:y0 + ch, x0:x0 + cw] < 128          # verde
    lab, _ = ndimage.label(cell)
    solid = ~cell; ys, xs = np.nonzero(solid); cy, cx = int(ys.mean()), int(xs.mean())
    hole = lab == lab[cy, cx]; ys, xs = np.nonzero(hole)
    hx0, hx1, hy0, hy1 = xs.min() + x0, xs.max() + x0 + 1, ys.min() + y0, ys.max() + y0 + 1
    kx = (hx1 - hx0) / (B - A); ky = (hy1 - hy0) / (B - A)
    box = (hx0 - A * kx, hy0 - A * ky, hx1 + (1 - B) * kx, hy1 + (1 - B) * ky)
    one = np.zeros_like(rgba); one[y0:y0 + ch, x0:x0 + cw] = rgba[y0:y0 + ch, x0:x0 + cw]
    im = Image.fromarray(one).transform((S * 2, S * 2), Image.EXTENT, box, Image.BICUBIC).resize((S, S), Image.LANCZOS)
    im.save(f'assets/ui/{n}.webp', quality=92, method=6)
    print(n, 'hole', hx1 - hx0, hy1 - hy0, 'box', [round(v) for v in box])
