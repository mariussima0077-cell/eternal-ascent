# v0.178.0: pune #A3 (tăietura de sus în jos) în locul cadrelor A1[4-7] + A2[0-3]. Poziția: cadrul 1 potrivit pe A1[4], cadrul 8 pe A2[3]
# (corpul, fără dâră), mutarea împărțită lin. Vechile cadre: art/hero/f1_atkA1_v167, f1_atkA2_v167. Folosire: place_a3.py <folder tăiat>
import sys, numpy as np
from PIL import Image
src = sys.argv[1]
def m(im):
    n = np.array(im); a = n[..., 3] > 120; fl = a & (n[..., 0] > 200) & (n[..., 1] > 110); return a & ~fl   # fără flacără
def best(a, b, rng=80):
    A, B = m(a), m(b); r = []
    for dx in range(-rng, rng + 1, 1):
        for dy in (-6, -3, 0, 3, 6):
            Bs = np.roll(np.roll(B, dx, axis=1), dy, axis=0); r.append(((A & Bs).sum() / max(1, (A | Bs).sum()), dx, dy))
    return max(r)
N = [Image.open(f'{src}/{i}.png') for i in range(8)]
s0 = best(Image.open('art/hero/f1_atkA1_v167/4.png'), N[0]); s7 = best(Image.open('art/hero/f1_atkA2_v167/3.png'), N[7]); print('start', s0, 'end', s7)
dst = [f'art/hero/f1_atkA1/{i}.png' for i in range(4, 8)] + [f'art/hero/f1_atkA2/{i}.png' for i in range(4)]
for i, (im, p) in enumerate(zip(N, dst)):
    k = i / 7; dx = round(s0[1] + (s7[1] - s0[1]) * k); dy = round(s0[2] + (s7[2] - s0[2]) * k)
    c = Image.new('RGBA', im.size, (0, 0, 0, 0)); c.paste(im, (dx, dy), im); c.save(p)
