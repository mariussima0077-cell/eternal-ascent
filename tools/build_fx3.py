"""Efecte de STATUS (7 dec 2026, Marius: „trebuie niște animații pentru stun etc.”) – #FXST1 stun (…apoi frozen, poison…).
Planșa 4×4 pe negru → 16 cadre în buclă, negru → alfa (ca build_fx2), celule de 200 px → assets/fx3_<nume>.webp (4×4).
Scrie și art/fx3/fx3.json: centrul efectului în celulă (cy) și lățimea lui (w), ca jocul să-l pună exact peste cap.
python3 tools/build_fx3.py"""
import os, json, numpy as np
from PIL import Image
R = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
FX = {'stun': 'FXST1_stun_16.png'}
C = 200; out = {}
for k, f in FX.items():
    im = Image.open(f'{R}/art/fx3/{f}').convert('RGB'); W, H = im.size
    cw, ch = W / 4, H / 4
    cells = [np.array(im.crop((round((i % 4) * cw), round((i // 4) * ch), round((i % 4 + 1) * cw), round((i // 4 + 1) * ch))).resize((C, C), Image.LANCZOS)).astype(np.float32) for i in range(16)]
    cells = [np.where(c.max(2, keepdims=True) < 12, 0, c) for c in cells]
    sh = np.zeros((4 * C, 4 * C, 3), np.float32)
    for n, c in enumerate(cells): sh[(n // 4) * C:(n // 4 + 1) * C, (n % 4) * C:(n % 4 + 1) * C] = c
    al = sh.max(2, keepdims=True) / 255; rgb = np.where(al > 0, sh / np.maximum(al, 1e-3), 0).clip(0, 255)
    Image.fromarray(np.concatenate([rgb, (al * 255).clip(0, 255)], 2).astype(np.uint8), 'RGBA').save(f'{R}/assets/fx3_{k}.webp', 'WEBP', quality=86, method=6)
    ys, xs = [], []
    for c in cells:
        m = c.max(2) > 60; r = np.where(m.any(1))[0]; q = np.where(m.any(0))[0]
        ys += [r.min() / C, r.max() / C]; xs += [q.min() / C, q.max() / C]
    out[k] = {'cy': round((np.median(ys[0::2]) + np.median(ys[1::2])) / 2, 3), 'w': round(np.median(xs[1::2]) - np.median(xs[0::2]), 3)}
    print(k, out[k], os.path.getsize(f'{R}/assets/fx3_{k}.webp') // 1024, 'KB')
json.dump(out, open(f'{R}/art/fx3/fx3.json', 'w'))
