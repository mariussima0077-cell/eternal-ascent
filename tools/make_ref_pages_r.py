# Referințele #R4 BAG, #R5 ITEM, #R6 DUNGEONS (schițe cu plăcile goale)
from PIL import Image, ImageDraw, ImageFont
F = '/usr/share/fonts/truetype/dejavu/DejaVuSans-Bold.ttf'
fs = ImageFont.truetype(F, 17); ft = ImageFont.truetype(F, 22); fr = ImageFont.truetype(F, 26)
GOLD, BLUE, GR = (255, 214, 130), (130, 190, 255), (0, 200, 0)
def phone(title):
    W, H, PW = 1024, 1536, 708; X0 = (W - PW) // 2
    im = Image.new('RGB', (W, H), (0, 0, 0)); d = ImageDraw.Draw(im); d.rectangle([X0, 0, X0 + PW, H], fill=(18, 20, 44))
    for x in (10, X0 + PW + 10):
        for k, t in enumerate(['BLACK', 'SIDE', '(cut)']): d.text((x + 30, 700 + k * 34), t, font=fr, fill=(255, 90, 90))
    d.text((X0 + 14, 14), title, font=ft, fill=GOLD)
    def box(x0, y0, x1, y1, t, c=GOLD, fill=None):
        d.rounded_rectangle([X0 + x0, y0, X0 + x1, y1], 14, outline=c, width=4, fill=fill)
        L = t.split('\n')
        for k, line in enumerate(L):
            w = d.textlength(line, font=fs); d.text((X0 + (x0 + x1) / 2 - w / 2, (y0 + y1) / 2 - 11 * len(L) + k * 22), line, font=fs, fill=c if not fill else (0, 0, 0))
    return im, d, box, X0
# R4 BAG
im, d, box, X0 = phone('#R4 BAG PAGE - full phone screen, EMPTY plates')
box(110, 60, 598, 145, 'TITLE PLATE (backpack emblem)'); box(612, 68, 690, 138, 'X')
box(18, 165, 230, 230, 'counter plate'); box(380, 165, 690, 230, 'AUTO EQUIP button (empty)')
for i in range(9):
    x = 18 + i * 75; box(x, 250, x + 68, 318, '')
d.text((X0 + 200, 322), '9 small square filter buttons (empty)', font=fs, fill=GOLD)
box(18, 350, 690, 1390, 'BIG ITEM GRID WINDOW\n(dark, empty, 5 columns of items\nadded by code)', BLUE)
box(470, 1335, 680, 1380, 'small button')
box(200, 1420, 508, 1500, 'CLOSE button (empty)')
im.save('art/ref/R4_bag_ref.jpg', quality=90)
# R5 ITEM WINDOW (popup on green)
im = Image.new('RGB', (1024, 1536), (0, 255, 0)); d = ImageDraw.Draw(im)
def b2(x0, y0, x1, y1, t, c=GOLD):
    d.rounded_rectangle([x0, y0, x1, y1], 14, outline=(110, 70, 0), width=5, fill=(40, 30, 55))
    L = t.split('\n')
    for k, line in enumerate(L):
        w = d.textlength(line, font=fs); d.text(((x0 + x1) / 2 - w / 2, (y0 + y1) / 2 - 11 * len(L) + k * 22), line, font=fs, fill=c)
d.text((40, 20), '#R5 ITEM WINDOW - popup on green, EMPTY plates', font=ft, fill=(0, 0, 0))
b2(110, 120, 914, 1420, ''); b2(290, 160, 734, 240, 'TITLE PLATE')
b2(160, 280, 380, 500, 'big square\nitem slot'); b2(410, 290, 864, 490, 'name + rarity + main stat\n(empty dark area)')
b2(160, 540, 864, 900, 'BONUS STATS box (empty)'); b2(160, 930, 864, 1160, 'INFO box (empty)')
b2(170, 1210, 500, 1310, 'big gold button'); b2(524, 1210, 854, 1310, 'big dark button')
d.text((300, 1440), 'outside the window: pure green', font=fs, fill=(0, 0, 0))
im.save('art/ref/R5_item_ref.jpg', quality=90)
# R6 DUNGEONS
im, d, box, X0 = phone('#R6 DUNGEONS PAGE - full phone screen, EMPTY plates')
box(110, 60, 598, 145, 'TITLE PLATE (tower emblem)'); box(612, 68, 690, 138, 'X')
for i in range(3):
    x = 18 + i * 226; box(x, 170, x + 216, 290, f'tab card {i+1}\n(empty)')
d.rounded_rectangle([X0 + 18, 310, X0 + 690, 1000], 16, outline=GOLD, width=6, fill=(0, 255, 0))
d.text((X0 + 120, 640), 'BIG SHOWCASE WINDOW - inside PURE GREEN\n(the dungeon picture is put here by code)', font=fs, fill=(0, 0, 0))
box(18, 1020, 690, 1250, 'INFO PLATE (empty, 3-4 lines of text by code)')
box(18, 1270, 690, 1350, 'small plate: entries / best floor (empty)')
box(160, 1390, 548, 1490, 'big ENTER button (empty)')
im.save('art/ref/R6_dungeons_ref.jpg', quality=90)
print('ok')
