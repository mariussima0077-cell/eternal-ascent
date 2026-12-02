# Referința #PF1 – fereastra PROFILE (pe verde) – python3 tools/make_ref_pf1.py
from PIL import Image, ImageDraw, ImageFont
F = '/usr/share/fonts/truetype/dejavu/DejaVuSans-Bold.ttf'
fs = ImageFont.truetype(F, 18); ft = ImageFont.truetype(F, 24)
im = Image.new('RGB', (1024, 1536), (0, 255, 0)); d = ImageDraw.Draw(im)
d.text((30, 24), '#PF1 PROFILE WINDOW - popup on pure green, EMPTY plates', font=ft, fill=(0, 0, 0))
G = (255, 214, 130)
def box(x0, y0, x1, y1, t, r=20, fill=(40, 30, 55), c=G):
    d.rounded_rectangle([x0, y0, x1, y1], r, outline=(110, 70, 0), width=5, fill=fill)
    L = t.split('\n')
    for k, line in enumerate(L):
        w = d.textlength(line, font=fs); d.text(((x0 + x1) / 2 - w / 2, (y0 + y1) / 2 - 12 * len(L) + k * 24), line, font=fs, fill=c)
box(112, 120, 912, 1440, '', r=40, fill=(30, 20, 45))
box(312, 150, 712, 240, 'TITLE PLATE')
d.ellipse([800, 150, 880, 230], outline=(110, 70, 0), width=5, fill=(160, 20, 30)); d.text((832, 178), 'X', font=fs, fill=G)
d.ellipse([402, 280, 622, 500], outline=(200, 160, 60), width=10, fill=(0, 255, 0)); d.text((420, 380), 'ROUND FRAME', font=fs, fill=(0, 0, 0)); d.text((430, 404), 'inside GREEN', font=fs, fill=(0, 0, 0))
box(182, 540, 842, 640, 'NAME PLATE (wide, rounded)', r=50)
d.ellipse([752, 552, 828, 628], outline=(110, 70, 0), width=4, fill=(200, 160, 60))
for i in range(3):
    x = 182 + i * 225; box(x, 700, x + 210, 820, f'small\nplate {i+1}')
box(182, 860, 842, 950, 'ROW PLATE (empty)')
box(182, 1000, 842, 1100, 'wide DARK button')
box(182, 1140, 842, 1240, 'wide DARK button')
box(182, 1280, 842, 1380, 'wide RED button', fill=(120, 20, 30))
im.save('art/ref/PF1_profile_ref.jpg', quality=90)
print('ok')
