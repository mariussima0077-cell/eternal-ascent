# Referințele Boss Rush: #B… concept = monstrul vechi (pixel, din istoria git) + boss-ul nou al cap. 1 ca stil
# Folosire: python3 tools/make_ref_rush.py B1 lgolem "MOLTEN TITAN"
import sys
from PIL import Image, ImageDraw, ImageFont
num, key, name = sys.argv[1], sys.argv[2], sys.argv[3]
F = '/usr/share/fonts/truetype/dejavu/DejaVuSans-Bold.ttf'
fb = ImageFont.truetype(F, 34); fs = ImageFont.truetype(F, 24)
old = Image.open(f'art/rush/old_{key}.webp').convert('RGBA'); n = 9; fw = old.width // n
c = Image.new('RGB', (1600, 1000), (28, 26, 34)); d = ImageDraw.Draw(c)
d.text((30, 20), f'#{num} {name} CONCEPT - Boss Rush', font=fb, fill=(255, 214, 130))
d.text((30, 80), 'OLD MONSTER (idea only):', font=fs, fill=(255, 255, 255))
for i, k in enumerate([0, 3, 6]):
    fr = old.crop((k * fw, 0, (k + 1) * fw, old.height)); fr = fr.resize((fr.width * 220 // fr.height, 220), Image.NEAREST)
    c.paste(fr, (30 + i * 330, 120), fr)
d.text((30, 380), 'NEW STYLE (same as this chapter 1 boss and hero):', font=fs, fill=(255, 255, 255))
st = Image.open('art/21_boss_concept.png').convert('RGB'); st.thumbnail((1000, 560)); c.paste(st, (30, 420))
h = Image.open('art/01b_hero_concept_chibi.png').convert('RGB'); h.thumbnail((520, 560)); c.paste(h, (1060, 420))
c.save(f'art/ref/{num}_{key}_concept_ref.jpg', quality=88); print('ok')
