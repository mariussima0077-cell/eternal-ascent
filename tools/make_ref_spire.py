# Referința #S1 – fereastra de REZULTAT a dungeon-ului (Spire / Boss Rush), pe verde, plăci goale
from PIL import Image, ImageDraw, ImageFont
F = '/usr/share/fonts/truetype/dejavu/DejaVuSans-Bold.ttf'
fs = ImageFont.truetype(F, 20); ft = ImageFont.truetype(F, 26)
GOLD = (255, 214, 130)
im = Image.new('RGB', (1024, 1024), (0, 255, 0)); d = ImageDraw.Draw(im)
def b(x0, y0, x1, y1, t, fill=(40, 30, 55), c=GOLD):
    d.rounded_rectangle([x0, y0, x1, y1], 14, outline=(110, 70, 0), width=5, fill=fill)
    L = t.split('\n')
    for k, line in enumerate(L):
        w = d.textlength(line, font=fs); d.text(((x0 + x1) / 2 - w / 2, (y0 + y1) / 2 - 12 * len(L) + k * 24), line, font=fs, fill=c)
d.text((24, 16), '#S1 DUNGEON RESULT WINDOW - popup on green, EMPTY plates', font=ft, fill=(0, 0, 0))
b(70, 110, 954, 950, '')
b(312, 60, 712, 150, 'tower crest on top', fill=(70, 40, 80))
b(190, 170, 834, 270, 'big TITLE PLATE (empty)')
b(170, 300, 854, 370, 'thin subtitle plate (empty)')
for i in range(5):
    x = 130 + i * 156; b(x, 420, x + 136, 600, f'reward\ncard {i+1}\n(empty)')
b(130, 640, 894, 760, 'wide empty dark plate (extra info)')
b(322, 800, 702, 900, 'big gold button (empty)', fill=(150, 110, 30), c=(0, 0, 0))
d.text((330, 975), 'outside the window: pure green', font=fs, fill=(0, 0, 0))
im.save('art/ref/S1_dg_result_ref.jpg', quality=90); print('ok')
