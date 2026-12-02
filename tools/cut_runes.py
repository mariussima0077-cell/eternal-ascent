# Taie #RF1 (4x2, 1536x1024, verde #00FF00) în assets/ui/rf/rune_*.webp (256x256).
# NATURE e verde → acolo se scoate doar verdele legat de margine (flood fill); la restul, cheie de verde normală (prinde și găurile din flăcări).
import sys, numpy as np
from PIL import Image
from scipy import ndimage
src = sys.argv[1] if len(sys.argv) > 1 else 'art/rf/RF1_runes.png'
im = np.array(Image.open(src).convert('RGB')).astype(np.int16); H, W, _ = im.shape
r, g, b = im[..., 0], im[..., 1], im[..., 2]; green = g - np.maximum(r, b)
def key_all():
    a = np.clip(255 - (green - 40) * 4, 0, 255); o = im.copy(); o[..., 1] = np.where(green > 0, np.maximum(r, b), g); return o, a
def key_flood():
    bgc = (g > 190) & (r < 90) & (b < 90) & (green > 130)
    lab, _ = ndimage.label(bgc); bd = set(np.unique(np.concatenate([lab[0], lab[-1], lab[:, 0], lab[:, -1]]))) - {0}
    bg = np.isin(lab, list(bd)); near = ndimage.binary_dilation(bg, iterations=3) & ~bg
    a = np.where(bg, 0, 255).astype(np.float32); e = near & (green > 40); a[e] = np.clip(255 - (green[e] - 40) * 3, 0, 255)
    o = im.copy(); o[..., 1] = np.where(near & (green > 0), np.maximum(r, b), g); return o, a
KA, KF = key_all(), key_flood()
names = ['fire', 'ice', 'blood', 'nature', 'gold', 'blast', 'dragon']; cw, ch = W // 4, H // 2
for i, n in enumerate(names):
    o, a = KF if n == 'nature' else KA
    x0, y0 = (i % 4) * cw, (i // 4) * ch
    cell = np.dstack([np.clip(o, 0, 255).astype(np.uint8), a.astype(np.uint8)])[y0:y0 + ch, x0:x0 + cw]
    ys, xs = np.where(cell[..., 3] > 30); crop = Image.fromarray(cell[ys.min():ys.max() + 1, xs.min():xs.max() + 1])
    s = max(crop.size); sq = Image.new('RGBA', (s, s), (0, 0, 0, 0)); sq.paste(crop, ((s - crop.size[0]) // 2, (s - crop.size[1]) // 2))
    sq.resize((256, 256), Image.LANCZOS).save(f'assets/ui/rf/rune_{n}.webp', quality=90)
print('ok')
