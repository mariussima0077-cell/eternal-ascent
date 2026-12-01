# Scoate fondul verde #00FF00 din cadre separate (ex. GIF de la ChatGPT), la fel ca cut_sheet.py.
# Folosire: python3 tools/key_green.py art/pet/f1_idle/*.png   (suprascrie fișierele)
import sys, numpy as np
from PIL import Image
for p in sys.argv[1:]:
    im = np.array(Image.open(p).convert('RGB')).astype(np.int16)
    r, g, b = im[..., 0], im[..., 1], im[..., 2]
    green = g - np.maximum(r, b)
    a = np.clip(255 - (green - 40) * 4, 0, 255).astype(np.uint8)
    im[..., 1] = np.where(green > 0, np.maximum(r, b), g)
    Image.fromarray(np.dstack([np.clip(im, 0, 255).astype(np.uint8), a])).save(p)
