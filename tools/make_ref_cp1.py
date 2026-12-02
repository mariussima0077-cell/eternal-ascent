# Referința #CP1 – fereastra COMPARE (pe verde) – python3 tools/make_ref_cp1.py
from PIL import Image, ImageDraw, ImageFont
F = '/usr/share/fonts/truetype/dejavu/DejaVuSans-Bold.ttf'
fs = ImageFont.truetype(F, 17); ft = ImageFont.truetype(F, 24)
im = Image.new('RGB', (1024, 1536), (0, 255, 0)); d = ImageDraw.Draw(im)
d.text((30, 18), '#CP1 COMPARE WINDOW - popup on pure green, EMPTY plates', font=ft, fill=(0, 0, 0))
G = (255, 214, 130); RIM = (110, 70, 0)
def box(x0, y0, x1, y1, t='', r=20, fill=(40, 30, 55), c=G, ty=None):
    d.rounded_rectangle([x0, y0, x1, y1], r, outline=RIM, width=5, fill=fill)
    if t:
        for k, line in enumerate(t.split('\n')):
            w = d.textlength(line, font=fs)
            y = (ty if ty is not None else (y0 + y1) / 2 - 10 * len(t.split('\n'))) + k * 22
            d.text(((x0 + x1) / 2 - w / 2, y), line, font=fs, fill=c)
box(60, 60, 964, 1476, '', r=40, fill=(30, 20, 45))                       # fereastra
box(282, 100, 742, 190, 'TITLE PLATE')                                     # titlul
box(110, 240, 370, 500, 'BIG SQUARE\nITEM FRAME\n(green inside)', r=26, fill=(0, 255, 0), c=(0, 0, 0))
box(185, 478, 335, 522, 'small gold tag', r=20, fill=(190, 130, 30), c=(60, 30, 0))
box(400, 250, 914, 490, '', r=22)                                          # placa info
d.line([425, 370, 890, 370], fill=G, width=3); d.text((560, 270), 'info plate', font=fs, fill=G)
box(425, 390, 505, 470, 'small\nsquare', r=12, fill=(0, 255, 0), c=(0, 0, 0))
box(110, 560, 914, 905, '', r=26)                                          # tabelul
d.text((360, 572), 'big table plate - 7 thin row stripes', font=fs, fill=G)
for k in range(7):
    y = 605 + k * 42
    d.rounded_rectangle([140, y, 884, y + 32], 10, outline=(90, 70, 120), width=2, fill=(52, 40, 72) if k % 2 else (36, 26, 50))
box(110, 945, 914, 1150, '', r=26)                                         # POWER
d.text((420, 960), 'power plate', font=fs, fill=G)
box(380, 995, 644, 1065, 'wide glowing slot', r=30, fill=(15, 8, 20))
box(437, 1080, 587, 1120, 'small pill', r=20, fill=(15, 8, 20))
box(110, 1200, 490, 1300, 'GOLD BUTTON', r=24, fill=(210, 150, 30), c=(60, 30, 0))
box(534, 1200, 914, 1300, 'DARK BUTTON', r=24, fill=(45, 35, 75))
box(312, 1340, 712, 1440, 'STAMP PLATE\n(gold seal, separate)', r=24, fill=(120, 30, 40))
im.save('art/ref/CP1_compare_ref.jpg', quality=90)
