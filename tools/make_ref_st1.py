# Referința #ST1 – fereastra SETTINGS (pe verde) – python3 tools/make_ref_st1.py
from PIL import Image, ImageDraw, ImageFont
F = '/usr/share/fonts/truetype/dejavu/DejaVuSans-Bold.ttf'
fs = ImageFont.truetype(F, 17); ft = ImageFont.truetype(F, 24)
im = Image.new('RGB', (1024, 1536), (0, 255, 0)); d = ImageDraw.Draw(im)
d.text((30, 18), '#ST1 SETTINGS WINDOW - popup on pure green, EMPTY plates', font=ft, fill=(0, 0, 0))
G = (255, 214, 130); RIM = (110, 70, 0)
def box(x0, y0, x1, y1, t='', r=20, fill=(40, 30, 55), c=G, tx=None):
    d.rounded_rectangle([x0, y0, x1, y1], r, outline=RIM, width=5, fill=fill)
    if t:
        w = d.textlength(t, font=fs); x = tx if tx is not None else (x0 + x1) / 2 - w / 2
        d.text((x, (y0 + y1) / 2 - 10), t, font=fs, fill=c)
def toggle(y0, y1):  # locașul întrerupătorului (gol, adâncit)
    d.rounded_rectangle([745, y0 + 14, 880, y1 - 14], 30, outline=(200, 160, 60), width=4, fill=(15, 8, 20))
    d.text((770, (y0 + y1) / 2 - 10), 'socket', font=fs, fill=(200, 160, 60))
def row(y0, y1, t):
    box(120, y0, 904, y1, t, r=24, tx=150); toggle(y0, y1)
def ribbon(y0, y1, t):
    d.polygon([(330, y0), (694, y0), (724, (y0 + y1) / 2), (694, y1), (330, y1), (300, (y0 + y1) / 2)], outline=RIM, fill=(90, 20, 40))
    w = d.textlength(t, font=fs); d.text((512 - w / 2, (y0 + y1) / 2 - 10), t, font=fs, fill=G)
def tall(y0, y1, t, n):
    box(120, y0, 904, y1, '', r=24); d.text((150, y0 + 12), t, font=fs, fill=G)
    gw = 740 / n
    for i in range(n):
        x = 142 + i * gw; box(int(x) + 6, y0 + 60, int(x + gw) - 6, y1 - 14, 'socket', r=14, fill=(15, 8, 20))
box(70, 60, 954, 1460, '', r=40, fill=(30, 20, 45))
box(312, 85, 712, 175, 'TITLE PLATE')
d.ellipse([812, 90, 892, 170], outline=RIM, width=5, fill=(160, 20, 30)); d.text((844, 118), 'X', font=fs, fill=G)
ribbon(200, 248, 'small ribbon 1 (empty)')
row(262, 342, 'row plate 1')
box(120, 357, 904, 437, 'row plate 2', r=24, tx=150)
d.rounded_rectangle([420, 386, 880, 408], 11, outline=(200, 160, 60), width=4, fill=(15, 8, 20)); d.text((560, 410), 'long slider groove', font=fs, fill=(200, 160, 60))
row(452, 532, 'row plate 3')
ribbon(556, 604, 'small ribbon 2 (empty)')
tall(618, 748, 'tall plate 1 – 5 small sockets', 5)
tall(762, 892, 'tall plate 2 – 3 sockets', 3)
tall(906, 1036, 'tall plate 3 – 2 sockets', 2)
for k, y in enumerate((1052, 1146, 1240, 1334)):
    row(y, y + 80, f'row plate {4 + k}')
im.save('art/ref/ST1_settings_ref.jpg', quality=90)
print('ok')
