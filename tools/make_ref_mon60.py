#!/usr/bin/env python3
"""Poze de referință pentru planșele noi 4x4 ale monștrilor (Marius, 7 dec 2026: „vezi care monștri au pierdut din claritate la 60 fps”).
Sus: monstrul mare (cadrul 1 din originalul HD) = cum arată; jos: cele 8 cadre vechi ale animației = ce mișcare face.
  python3 tools/make_ref_mon60.py MV1 goblin 0 "GOBLIN - WALK"   (rândul 0 = walk, 1 = attack, 2 = skill la monștrii cu 4 rânduri)
"""
import sys
from PIL import Image, ImageDraw, ImageFont
num, k, row, title = sys.argv[1], sys.argv[2], int(sys.argv[3]), sys.argv[4]
im = Image.open(f'art/mon_hd/mon_{k}.webp').convert('RGBA')
cw, ch = 480, 400
G = (0, 255, 0, 255)
cell = lambda i: im.crop(((i % 8) * cw, (i // 8) * ch, (i % 8 + 1) * cw, (i // 8 + 1) * ch))
W, H = 1536, 1024
out = Image.new('RGBA', (W, H), G)
try: F = ImageFont.truetype('/usr/share/fonts/truetype/dejavu/DejaVuSans-Bold.ttf', 34); f2 = ImageFont.truetype('/usr/share/fonts/truetype/dejavu/DejaVuSans-Bold.ttf', 22)
except Exception: F = f2 = ImageFont.load_default()
d = ImageDraw.Draw(out)
big = cell(0).resize((int(cw * 1.45), int(ch * 1.45)), Image.LANCZOS)
out.alpha_composite(big, ((W - big.width) // 2, 40))
d.rectangle((0, 0, W, 44), fill=(0, 0, 0, 255)); d.text((14, 4), f'#{num} {title} - CHARACTER (do not redesign)', font=F, fill='white')
y0 = 650; d.rectangle((0, y0 - 40, W, y0), fill=(0, 0, 0, 255))
d.text((14, y0 - 36), f'#{num} OLD 8 FRAMES = motion idea only (make 16 new clean frames)', font=f2, fill='white')
s = W / 8
for n in range(8):
    c = cell(row * 8 + n).resize((int(s), int(s * ch / cw)), Image.LANCZOS)
    out.alpha_composite(c, (int(n * s), y0 + 10))
    d.text((int(n * s) + 8, y0 + 12), str(n + 1), font=f2, fill='black')
out.convert('RGB').save(f'art/ref/{num}_{k}_ref.jpg', quality=90)
print(f'art/ref/{num}_{k}_ref.jpg')
