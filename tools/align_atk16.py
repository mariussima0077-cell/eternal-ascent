# v0.166: aliniază cele 16 cadre ale atacului (#A1 + #A2) după tăiere: A1 cadrul 0 pe idle, A2 cadrul 0 pe A1 cadrul 7,
# A2 cadrul 7 pe idle (mutarea dintre ele împărțită pe cadre = eroul se întoarce în stance). Rulează O SINGURĂ DATĂ după cut_free.
import numpy as np
from PIL import Image
def m(p): return np.array(Image.open(p))[..., 3] > 120
def best(a, b, rng=70):
    A, B = m(a), m(b); r = []
    for dx in range(-rng, rng + 1):
        Bs = np.roll(B, dx, axis=1); r.append(((A & Bs).sum() / max(1, (A | Bs).sum()), dx))
    return max(r)[1]
I = 'art/hero/f1_idle/0.png'; A1 = 'art/hero/f1_atkA1/%d.png'; A2 = 'art/hero/f1_atkA2/%d.png'
s1 = best(I, A1 % 0)
s20 = s1 + best(A1 % 7, A2 % 0); s27 = best(I, A2 % 7)
shifts = [(A1 % i, s1) for i in range(8)] + [(A2 % i, round(s20 + (s27 - s20) * i / 7)) for i in range(8)]
for p, dx in shifts:
    im = Image.open(p); c = Image.new('RGBA', im.size, (0, 0, 0, 0)); c.paste(im, (dx, 0)); c.save(p); print(p, dx)
