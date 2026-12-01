# Referința #R3 – ecranul de încărcare pe tot ecranul (pagina de telefon 708x1536 în mijloc, margini negre)
from PIL import Image, ImageDraw, ImageFont
F = '/usr/share/fonts/truetype/dejavu/DejaVuSans-Bold.ttf'
fb = ImageFont.truetype(F, 24); fs = ImageFont.truetype(F, 18); fr = ImageFont.truetype(F, 26)
W, H, PW = 1024, 1536, 708; X0 = (W - PW) // 2
c = Image.new('RGB', (W, H), (0, 0, 0)); d = ImageDraw.Draw(c)
d.rectangle([X0, 0, X0 + PW, H], fill=(30, 22, 40))
for x in (10, X0 + PW + 10):
    for k, t in enumerate(['BLACK', 'SIDE', '(cut)']): d.text((x + 30, 700 + k * 34), t, font=fr, fill=(255, 90, 90))
def box(x0, y0, x1, y1, t, col=(255, 214, 130)):
    d.rounded_rectangle([X0 + x0, y0, X0 + x1, y1], 16, outline=col, width=4)
    for k, line in enumerate(t.split('\n')):
        w = d.textlength(line, font=fs); d.text((X0 + (x0 + x1) / 2 - w / 2, (y0 + y1) / 2 - 11 * len(t.split('\n')) + k * 22), line, font=fs, fill=col)
d.text((X0 + 14, 14), '#R3 LOADING SCREEN - full phone screen', font=fb, fill=(255, 214, 130))
box(60, 120, 648, 330, 'GAME LOGO\n"ETERNAL ASCENT"\n(gold letters, the ONLY text)')
h = Image.open('art/hero/f1_idle/0.png').convert('RGBA'); h = h.crop(h.getbbox()); k = 560 / h.height; h = h.resize((int(h.width * k), 560))
c.paste(h, (X0 + 354 - h.width // 2 - 40, 1180 - 560), h)
d.text((X0 + 120, 1190), 'the hero, big, epic pose, castle + red moon behind', font=fs, fill=(220, 220, 220))
box(60, 1260, 648, 1300, 'EMPTY loading bar (dark inside)')
box(40, 1350, 236, 1410, 'empty button'); box(256, 1350, 452, 1410, 'empty button'); box(472, 1350, 668, 1410, 'empty button')
c.save('art/ref/R3_loading_ref.jpg', quality=90); print('ok')
