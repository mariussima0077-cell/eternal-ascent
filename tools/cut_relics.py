# Taie o planșă de relicve (#RL1 / #RL2 / #RL3: 1536x1024, 3x2 celule 512x512, verde #00FF00, a 6-a goală)
# în assets/ui/rl/rl_<owner>_<element>.webp (256x256). Verdele se scoate doar de la margine (flood fill), ca să rămână verdele din NATURE.
# Folosire: python3 tools/cut_relics.py art/rl/RL1_hero.png hero
import sys, numpy as np
from PIL import Image
from scipy import ndimage
src, owner = sys.argv[1], sys.argv[2]
im = np.array(Image.open(src).convert('RGB')).astype(np.int16); H, W, _ = im.shape
r, g, b = im[..., 0], im[..., 1], im[..., 2]; green = g - np.maximum(r, b)
bgc = (g > 180) & (r < 110) & (b < 110) & (green > 110)
lab, _ = ndimage.label(bgc); bd = set(np.unique(np.concatenate([lab[0], lab[-1], lab[:, 0], lab[:, -1]]))) - {0}
cw, ch = W // 3, H // 2
for x in range(1, 3): bd |= set(np.unique(lab[:, x * cw])) - {0}          # cell borders too
bd |= set(np.unique(lab[ch])) - {0}
bg = np.isin(lab, list(bd)); near = ndimage.binary_dilation(bg, iterations=3) & ~bg
a = np.where(bg, 0, 255).astype(np.float32); e = near & (green > 30); a[e] = np.clip(255 - (green[e] - 30) * 3, 0, 255)
o = im.copy(); o[..., 1] = np.where(near & (green > 0), np.maximum(r, b), g)
rgba = np.dstack([np.clip(o, 0, 255).astype(np.uint8), a.astype(np.uint8)])
# fără verde în relicvă (toate în afară de NATURE): cheie de verde completă – scoate și aura verde rămasă în flăcări / sclipiri
ka = np.clip(255 - (green - 40) * 4, 0, 255); ko = im.copy(); ko[..., 1] = np.where(green > 0, np.maximum(r, b), g)
rgbk = np.dstack([np.clip(ko, 0, 255).astype(np.uint8), ka.astype(np.uint8)])
for i, el in enumerate(['fire', 'ice', 'blood', 'nature', 'gold']):
    x0, y0 = (i % 3) * cw, (i // 3) * ch; cell = (rgba if el == 'nature' else rgbk)[y0:y0 + ch, x0:x0 + cw]
    ys, xs = np.where(cell[..., 3] > 30); c = Image.fromarray(cell[ys.min():ys.max() + 1, xs.min():xs.max() + 1])
    s = max(c.size); sq = Image.new('RGBA', (s, s), (0, 0, 0, 0)); sq.paste(c, ((s - c.size[0]) // 2, (s - c.size[1]) // 2))
    sq.resize((256, 256), Image.LANCZOS).save(f'assets/ui/rl/rl_{owner}_{el}.webp', quality=90)
print('ok', owner)
