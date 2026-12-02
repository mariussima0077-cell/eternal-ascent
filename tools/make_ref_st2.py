# Referința #ST2 – piesele SETTINGS (pe verde) – python3 tools/make_ref_st2.py
from PIL import Image, ImageDraw, ImageFont
F = '/usr/share/fonts/truetype/dejavu/DejaVuSans-Bold.ttf'
fs = ImageFont.truetype(F, 20); ft = ImageFont.truetype(F, 26)
im = Image.new('RGB', (1024, 1024), (0, 255, 0)); d = ImageDraw.Draw(im)
d.text((30, 20), '#ST2 SETTINGS PARTS - on pure green, no text', font=ft, fill=(0, 0, 0))
def lab(x, y, t): d.text((x, y), t, font=fs, fill=(0, 0, 0))
d.rounded_rectangle([80, 110, 480, 270], 80, outline=(200, 160, 60), width=6, fill=(110, 50, 180)); lab(80, 280, '1 ON fill (glowing purple pill, 2.5:1)')
d.ellipse([600, 100, 780, 280], outline=(140, 100, 30), width=6, fill=(230, 190, 110)); lab(560, 290, '2 round gold knob')
d.rounded_rectangle([80, 400, 940, 560], 30, outline=(220, 180, 255), width=6, fill=(120, 60, 200)); lab(80, 570, '3 SELECTED button glow plate (wide, 5:1)')
d.rounded_rectangle([80, 700, 940, 760], 30, outline=(220, 180, 255), width=4, fill=(140, 70, 220)); lab(80, 770, '4 slider fill bar (long, thin, glowing purple)')
im.save('art/ref/ST2_settings_parts_ref.jpg', quality=90); print('ok')
