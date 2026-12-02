# Referința #PC1 – rama de PC (9-slice: colțuri decorate, laturi simple care se pot întinde), interiorul verde – python3 tools/make_ref_pc1.py
from PIL import Image, ImageDraw, ImageFont
F = '/usr/share/fonts/truetype/dejavu/DejaVuSans-Bold.ttf'
fs = ImageFont.truetype(F, 18); ft = ImageFont.truetype(F, 24)
im = Image.new('RGB', (1024, 1024), (0, 255, 0)); d = ImageDraw.Draw(im)
B = 90
d.rounded_rectangle([40, 40, 984, 984], 60, fill=(40, 30, 55), outline=(200, 160, 60), width=6)
d.rounded_rectangle([40 + B, 40 + B, 984 - B, 984 - B], 30, fill=(0, 255, 0), outline=(200, 160, 60), width=6)
for x, y in [(40, 40), (984 - 200, 40), (40, 984 - 200), (984 - 200, 984 - 200)]:
    d.rectangle([x, y, x + 200, y + 200], outline=(255, 60, 60), width=3)
for cx, cy in [(512, 85), (512, 939)]:
    d.ellipse([cx - 40, cy - 40, cx + 40, cy + 40], outline=(255, 60, 60), width=3)
d.text((240, 470), '#PC1 GAME FRAME - inside PURE GREEN', font=ft, fill=(0, 0, 0))
d.text((250, 510), 'red squares = ornate corners (all 4 alike)', font=fs, fill=(0, 0, 0))
d.text((250, 540), 'red circles = one gem in the middle top/bottom', font=fs, fill=(0, 0, 0))
d.text((250, 570), 'border between corners: SIMPLE, uniform', font=fs, fill=(0, 0, 0))
d.text((250, 600), '(it will be stretched)', font=fs, fill=(0, 0, 0))
im.save('art/ref/PC1_frame_ref.jpg', quality=90)
print('ok')
