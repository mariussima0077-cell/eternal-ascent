# Referința #D17 – pagina DRONES PE TOT ECRANUL, aceeași așezare ca PETS (#P24) (Marius: „să iasă pe toată pagina”).
# ChatGPT dă doar 1024x1536, dar telefonul e ~9:19.5 → pagina e desenată ca un ecran de telefon înalt (708x1536)
# în mijlocul pozei, marginile din stânga/dreapta negre (le tăiem). Textul, petul și iconițele le pune codul.
from PIL import Image, ImageDraw, ImageFont
F = '/usr/share/fonts/truetype/dejavu/DejaVuSans-Bold.ttf'
W, H, PW = 1024, 1536, 708
X0 = (W - PW) // 2; X1 = X0 + PW
im = Image.new('RGB', (W, H), (0, 0, 0)); d = ImageDraw.Draw(im)
d.rectangle([X0, 0, X1, H], fill=(18, 20, 44))
fs = ImageFont.truetype(F, 17); ft = ImageFont.truetype(F, 22); fb = ImageFont.truetype(F, 26)
GOLD, BLUE, SIL, RED = (255, 214, 130), (130, 190, 255), (210, 220, 240), (255, 90, 90)

def box(x0, y0, x1, y1, t, c=GOLD):
    x0 += X0; x1 += X0
    d.rounded_rectangle([x0, y0, x1, y1], 16, outline=c, width=4)
    L = t.split('\n')
    for k, line in enumerate(L):
        tw = d.textlength(line, font=fs)
        d.text(((x0 + x1) / 2 - tw / 2, (y0 + y1) / 2 - 11 * len(L) + k * 22), line, font=fs, fill=c)

def pet(i, cx, cy, size):
    t = Image.open(f'art/drone/form{i}.png').convert('RGBA'); t = t.crop(t.getbbox())
    k = size / max(t.size); t = t.resize((int(t.width * k), int(t.height * k)))
    im.paste(t, (int(X0 + cx - t.width / 2), int(cy - t.height / 2)), t)

for x in (8, X1 + 8):
    for k, line in enumerate(['BLACK', 'EMPTY', 'SIDE', '(cut)']):
        d.text((x + 30, 700 + k * 34), line, font=fb, fill=RED)
d.text((X0 + 14, 14), '#D17 DRONE PAGE - full phone screen', font=ft, fill=GOLD)
d.text((X0 + 14, 42), 'tall page 708x1536 in the middle, EMPTY plates', font=fs, fill=SIL)
box(110, 80, 598, 165, 'TITLE PLATE (gear + crystal emblem)')
box(612, 88, 690, 158, 'X')
box(18, 185, 690, 860, '', BLUE)
d.text((X0 + 60, 200), 'BIG SHOWCASE: arcane workshop / hangar,', font=fs, fill=BLUE)
d.text((X0 + 60, 222), 'blue crystals, glowing round pedestal', font=fs, fill=BLUE)
box(184, 258, 524, 312, 'NAME + STARS plate', SIL)
pet(1, 354, 590, 300); d.text((X0 + 240, 820), '(drone drawn by code)', font=fs, fill=(200, 200, 200))
box(34, 540, 94, 610, '<'); box(614, 540, 674, 610, '>')
box(18, 880, 690, 1020, '', GOLD); d.text((X0 + 150, 888), 'EVOLUTION ROW: 4 round slots', font=fs, fill=GOLD)
for i in range(4):
    cx = 106 + 165 * i; d.ellipse([X0 + cx - 56, 915, X0 + cx + 56, 1012], outline=GOLD, width=4); pet(i + 1, cx, 963, 80)
box(18, 1040, 690, 1120, 'LEVEL BAR + STATS plate')
box(18, 1140, 346, 1390, 'UPGRADE panel\n(level + cost)\n\n[big gold button]\n[small MAX]')
box(362, 1140, 690, 1390, '')
d.text((X0 + 440, 1150), 'SKILLS panel', font=fs, fill=GOLD)
for r in range(4):
    y = 1180 + r * 52; d.rounded_rectangle([X0 + 376, y, X0 + 676, y + 44], 8, outline=SIL, width=3)
    d.rounded_rectangle([X0 + 380, y + 3, X0 + 418, y + 41], 6, outline=GOLD, width=3)
d.text((X0 + 430, 1192), '4 rows: SQUARE icon slot', font=fs, fill=SIL); d.text((X0 + 430, 1244), '+ empty text area', font=fs, fill=SIL)
box(18, 1410, 690, 1500, 'DRONE GEARS counter plate (wide)')
im.save('art/ref/D17_drone_page_ref.jpg', quality=90)
print('art/ref/D17_drone_page_ref.jpg')
