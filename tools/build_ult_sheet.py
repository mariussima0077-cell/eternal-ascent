# v0.170: planșa DRAGONFIRE WRATH cu cadrele de legătură #W: art/hero/f1_ult24/0-23 (cele 24 de cadre vechi, 480×400)
# + #W1 (cadrele 1-6 între 8 și 9) [+ #W2 când vine]. Ieșire assets/hero_f1_ult.webp, 8 coloane.
import os
from PIL import Image
U = [f'art/hero/f1_ult24/{i}.png' for i in range(24)]
order = U[:9] + [f'art/hero/f1_ultW1/{i}.png' for i in range(1, 7)] + U[9:]
if os.path.isdir('art/hero/f1_ultW2'):   # #W2: între cadrele vechi 17 și 18
    k = order.index(U[18]); order = order[:k] + [f'art/hero/f1_ultW2/{i}.png' for i in range(1, 7)] + order[k:]
rows = (len(order) + 7) // 8
sheet = Image.new('RGBA', (480 * 8, 400 * rows), (0, 0, 0, 0))
for n, p in enumerate(order): sheet.paste(Image.open(p).convert('RGBA'), ((n % 8) * 480, (n // 8) * 400))
sheet.save('assets/hero_f1_ult.webp', 'WEBP', quality=88, method=6)
print(len(order), 'cadre', rows, 'rânduri; hit (cadrul vechi 19) =', order.index(U[19]))
