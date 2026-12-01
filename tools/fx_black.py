# Planșă de efect pe fond NEGRU (grilă cols×rows) → planșă transparentă (negru = transparent, culoarea păstrată), redimensionată.
# Folosire: python3 tools/fx_black.py art/pet/P6_pet_clawfx.png assets/fx_petclaw.webp 4 2 0.5
import sys, numpy as np
from PIL import Image
src, dst, cols, rows, k = sys.argv[1], sys.argv[2], int(sys.argv[3]), int(sys.argv[4]), float(sys.argv[5])
a = np.array(Image.open(src).convert('RGB')).astype(np.float32) / 255
H, W = a.shape[:2]; cw, ch = W // cols, H // rows
al = a.max(axis=2); al = np.clip((al - .04) / .96, 0, 1)          # zgomotul negru dispare
rgb = np.where(al[..., None] > 0, a / np.maximum(a.max(axis=2, keepdims=True), 1e-4), 0)
yy, xx = np.mgrid[0:ch, 0:cw]                                       # margini estompate în fiecare celulă
fade = np.clip(np.minimum(np.minimum(yy, ch - 1 - yy), np.minimum(xx, cw - 1 - xx)) / 20, 0, 1)
al = al * np.tile(fade, (rows, cols))
out = Image.fromarray(np.dstack([rgb * 255, al * 255]).clip(0, 255).astype(np.uint8))
out = out.resize((round(W * k), round(H * k)), Image.LANCZOS)
out.save(dst, quality=85, method=6); print(dst, out.size)
