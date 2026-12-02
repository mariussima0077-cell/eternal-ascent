# Referința #T1 – tutorialul: fereastra de explicație, mânuța, butonul SKIP, pe verde – python3 tools/make_ref_t1.py
from PIL import Image, ImageDraw, ImageFont
F = '/usr/share/fonts/truetype/dejavu/DejaVuSans-Bold.ttf'
fs = ImageFont.truetype(F, 18); ft = ImageFont.truetype(F, 24)
im = Image.new('RGB', (1024, 1024), (0, 255, 0)); d = ImageDraw.Draw(im)
d.text((30, 24), '#T1 TUTORIAL PIECES - on pure green, EMPTY', font=ft, fill=(0, 0, 0))
def box(x0, y0, x1, y1, t, r=24):
    d.rounded_rectangle([x0, y0, x1, y1], r, outline=(60, 40, 0), width=6, fill=(40, 30, 55))
    L = t.split('\n')
    for k, line in enumerate(L):
        w = d.textlength(line, font=fs); d.text(((x0 + x1) / 2 - w / 2, (y0 + y1) / 2 - 12 * len(L) + k * 24), line, font=fs, fill=(255, 214, 130))
box(62, 100, 962, 520, '1 DIALOG WINDOW\nsmall title plate at the top edge (empty)\nbig dark empty inside for 3 lines of text')
box(362, 80, 662, 140, 'title plate', r=20)
box(80, 640, 380, 900, '2 POINTING HAND\n(gauntlet, index finger\npointing straight UP)')
box(520, 720, 840, 820, '3 SKIP button (empty)', r=50)
d.text((30, 960), 'everything else: pure flat green #00FF00', font=fs, fill=(0, 0, 0))
im.save('art/ref/T1_tutorial_ref.jpg', quality=90)
print('ok')
