# Referința #P24 – schița paginii PETS noi (zonele goale; textul, petul și iconițele le pune codul)
from PIL import Image, ImageDraw, ImageFont
F = '/usr/share/fonts/truetype/dejavu/DejaVuSans-Bold.ttf'
W, H = 1024, 1536
im = Image.new('RGB', (W, H), (18, 20, 44)); d = ImageDraw.Draw(im)
fs = ImageFont.truetype(F, 20); ft = ImageFont.truetype(F, 34)
GOLD, BLUE, SIL = (255, 214, 130), (130, 190, 255), (210, 220, 240)

def box(x0, y0, x1, y1, t, c=GOLD):
    d.rounded_rectangle([x0, y0, x1, y1], 18, outline=c, width=4)
    L = t.split('\n')
    for k, line in enumerate(L):
        tw = d.textlength(line, font=fs)
        d.text(((x0 + x1) / 2 - tw / 2, (y0 + y1) / 2 - 13 * len(L) + k * 26), line, font=fs, fill=c)

def pet(i, cx, cy, size):
    t = Image.open(f'art/pet/f{i}_idle/0.png').convert('RGBA'); t = t.crop(t.getbbox())
    k = size / max(t.size); t = t.resize((int(t.width * k), int(t.height * k)))
    im.paste(t, (int(cx - t.width / 2), int(cy - t.height / 2)), t)

d.rectangle([0, 0, W, 70], fill=(8, 8, 18)); d.text((20, 16), '#P24  PET PAGE – layout sketch (EMPTY plates)', font=ft, fill=GOLD)
box(212, 95, 812, 175, 'TITLE PLATE (empty, paw + moon emblem)')
box(900, 100, 990, 175, 'X')
box(60, 195, 964, 730, '', BLUE)
d.text((250, 210), 'BIG SHOWCASE: moonlit night, huge full moon, crystal forest', font=fs, fill=BLUE)
d.text((330, 236), 'glowing silver-blue round pedestal at the bottom', font=fs, fill=BLUE)
box(312, 270, 712, 330, 'NAME + STARS plate (empty)', SIL)
pet(3, 512, 520, 330); d.text((410, 690), '(pet drawn by code)', font=fs, fill=(200, 200, 200))
box(80, 440, 150, 520, '<'); box(874, 440, 944, 520, '>')
box(60, 750, 964, 910, '', GOLD); d.text((270, 760), 'EVOLUTION ROW: 4 round slots joined by a line', font=fs, fill=GOLD)
for i in range(4):
    cx = 170 + 228 * i; d.ellipse([cx - 62, 795, cx + 62, 900], outline=GOLD, width=4); pet(i + 1, cx, 848, 90)
box(60, 930, 964, 1020, 'LEVEL BAR + STATS plate (empty)')
box(60, 1040, 500, 1330, 'UPGRADE panel\n(level + cost row)\n\n[ big gold button ] [ small MAX ]')
box(524, 1040, 964, 1330, 'EVOLVE panel\n(4 short rows)\n\n[ big button ]')
box(60, 1350, 600, 1440, 'wide PET SKILLS button plate (empty)')
box(624, 1350, 964, 1440, 'PET ESSENCE counter')
im.save('art/ref/P24_pet_page_ref.jpg', quality=90)
print('art/ref/P24_pet_page_ref.jpg')
