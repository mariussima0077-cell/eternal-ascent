# Referința #SS1 SELECT STAGE (schiță cu plăcile goale) – python3 tools/make_ref_stage.py
from PIL import Image, ImageDraw, ImageFont
F = '/usr/share/fonts/truetype/dejavu/DejaVuSans-Bold.ttf'
fs = ImageFont.truetype(F, 17); ft = ImageFont.truetype(F, 22); fr = ImageFont.truetype(F, 26)
GOLD, BLUE = (255, 214, 130), (130, 190, 255)
W, H, PW = 1024, 1536, 708; X0 = (W - PW) // 2
im = Image.new('RGB', (W, H), (0, 0, 0)); d = ImageDraw.Draw(im); d.rectangle([X0, 0, X0 + PW, H], fill=(18, 20, 44))
for x in (10, X0 + PW + 10):
    for k, t in enumerate(['BLACK', 'SIDE', '(cut)']): d.text((x + 30, 700 + k * 34), t, font=fr, fill=(255, 90, 90))
d.text((X0 + 14, 14), '#SS1 SELECT STAGE PAGE - full phone screen, EMPTY plates', font=ft, fill=GOLD)
def box(x0, y0, x1, y1, t, c=GOLD, r=14):
    d.rounded_rectangle([X0 + x0, y0, X0 + x1, y1], r, outline=c, width=4)
    L = t.split('\n')
    for k, line in enumerate(L):
        w = d.textlength(line, font=fs); d.text((X0 + (x0 + x1) / 2 - w / 2, (y0 + y1) / 2 - 11 * len(L) + k * 22), line, font=fs, fill=c)
def circ(cx, cy, r, t):
    d.ellipse([X0 + cx - r, cy - r, X0 + cx + r, cy + r], outline=GOLD, width=4)
    w = d.textlength(t, font=fs); d.text((X0 + cx - w / 2, cy - 10), t, font=fs, fill=GOLD)
box(110, 60, 598, 145, 'TITLE PLATE (map / scroll emblem)'); circ(651, 103, 38, 'X')
box(18, 175, 690, 290, 'CHAPTER PLATE (empty, wide, rounded)', r=50)
circ(80, 232, 42, 'btn'); circ(628, 232, 42, 'btn')
box(18, 320, 690, 1150, 'BIG STAGE GRID WINDOW\n(dark, almost plain inside,\n5 columns of stage buttons added by code)', BLUE)
box(40, 1180, 668, 1300, 'thin HINT plate (empty, 2 lines of text by code)')
box(160, 1370, 548, 1480, 'big GOLD button (empty)')
im.save('art/ref/SS1_stage_select_ref.jpg', quality=90)
print('ok')
