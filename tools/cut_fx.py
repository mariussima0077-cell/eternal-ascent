# Taie o planșă de efect (fond NEGRU, grilă 4×2 de 384×512) în cadre transparente:
# negrul → transparență, fiecare rând aliniat cu cercul (jos-ul strălucirii) la linia BASE, marginile celulei estompate.
# Folosire: python3 tools/cut_fx.py art/09_1_fx_part1.png art/fx/dragonfire_p1
import sys, os
import numpy as np
from PIL import Image
BASE = 470
src, out = sys.argv[1], sys.argv[2]
a = np.array(Image.open(src).convert('RGB')).astype(np.float32)
H, W = a.shape[:2]; cw, ch = W // 4, H // 2
os.makedirs(out, exist_ok=True)
yy, xx = np.mgrid[0:ch, 0:cw]
fade = np.clip(yy / 50, 0, 1) * np.clip(xx / 24, 0, 1) * np.clip((cw - 1 - xx) / 24, 0, 1)
for r in range(2):
    row = a[r * ch:(r + 1) * ch]
    lum = row.max(axis=2)
    ys = np.where((lum > 90).sum(axis=1) > 20)[0]
    dy = BASE - ys.max()                     # mută rândul ca jos-ul cercului să fie la BASE
    for c in range(4):
        cell = row[:, c * cw:(c + 1) * cw]
        sh = np.zeros_like(cell)
        if dy >= 0: sh[dy:] = cell[:ch - dy]
        else: sh[:ch + dy] = cell[-dy:]
        sh *= fade[..., None]
        al = sh.max(axis=2)
        rgb = np.where(al[..., None] > 0, sh / np.maximum(al[..., None], 1) * 255, 0)
        Image.fromarray(np.dstack([rgb, al]).clip(0, 255).astype(np.uint8), 'RGBA').save(f'{out}/{r * 4 + c}.png')
    print('rând', r, 'mutat', dy, 'px')
