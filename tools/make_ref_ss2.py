# Referința #SS2 – butoanele de etapă (5 stări) + placa selectorului cu 2 butoane rotunde, pe verde – python3 tools/make_ref_ss2.py
from PIL import Image, ImageDraw, ImageFont
F = '/usr/share/fonts/truetype/dejavu/DejaVuSans-Bold.ttf'
fs = ImageFont.truetype(F, 17); ft = ImageFont.truetype(F, 24)
im = Image.new('RGB', (1024, 1024), (0, 255, 0)); d = ImageDraw.Draw(im)
d.text((30, 24), '#SS2 STAGE BUTTONS + SELECTOR PLATE - on pure green, EMPTY', font=ft, fill=(0, 0, 0))
names = ['1 BEATEN\n(gold rim)', '2 CURRENT\n(purple glow)', '3 NEXT\n(green glow)', '4 LOCKED\n(dark + lock)', '5 BOSS\n(red rim +\nsmall skull)']
for i, n in enumerate(names):
    x = 32 + i * 196; y = 150
    d.rounded_rectangle([x, y, x + 170, y + 170], 22, outline=(60, 40, 0), width=6, fill=(40, 30, 55))
    L = n.split('\n')
    for k, line in enumerate(L):
        w = d.textlength(line, font=fs); d.text((x + 85 - w / 2, y + 190 + k * 22), line, font=fs, fill=(0, 0, 0))
d.text((32, 430), 'center of buttons 1,2,3,5 EMPTY (numbers added by code)', font=fs, fill=(0, 0, 0))
d.rounded_rectangle([62, 560, 962, 720], 80, outline=(60, 40, 0), width=6, fill=(40, 30, 55))
for cx in (150, 874):
    d.ellipse([cx - 62, 578, cx + 62, 702], outline=(60, 40, 0), width=6, fill=(200, 160, 60))
    w = d.textlength('round gold', font=fs); d.text((cx - w / 2, 630), 'round gold', font=fs, fill=(0, 0, 0))
w = d.textlength('6 SELECTOR PLATE (empty middle)', font=fs); d.text((512 - w / 2, 630), '6 SELECTOR PLATE (empty middle)', font=fs, fill=(255, 214, 130))
d.text((32, 760), 'everything else: pure flat green #00FF00', font=fs, fill=(0, 0, 0))
im.save('art/ref/SS2_stage_buttons_ref.jpg', quality=90)
print('ok')
