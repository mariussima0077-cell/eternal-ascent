"""Sketch for prompt #RW1 (reward window background) – 1024x1536, page 1024x1422 centered, black bars top/bottom.
Positions in % of the page = the same as the code (sysResult / RD_CARDS / #exrOk)."""
from PIL import Image, ImageDraw, ImageFont

W, H = 1024, 1536
PH = round(W * 1478 / 1064)          # page height 1422
TOP = (H - PH) // 2                  # black bar 57 px
im = Image.new('RGB', (W, H), '#000000')
d = ImageDraw.Draw(im)
def R(x, y, w, h):                   # % of the page -> px
    return (x * W / 100, TOP + y * PH / 100, (x + w) * W / 100, TOP + (y + h) * PH / 100)
try:
    F = ImageFont.truetype('/usr/share/fonts/truetype/dejavu/DejaVuSans-Bold.ttf', 30)
    FB = ImageFont.truetype('/usr/share/fonts/truetype/dejavu/DejaVuSans-Bold.ttf', 56)
except OSError:
    F = FB = ImageFont.load_default()
d.rectangle(R(0, 0, 100, 100), fill='#2a1638', outline='#d8a84a', width=10)          # page frame
d.text((W / 2, TOP + 150), '#RW1 REWARD WINDOW', fill='#ffffff', font=FB, anchor='mt')
def box(r, fill, label, outline='#d8a84a'):
    d.rounded_rectangle(r, 18, fill=fill, outline=outline, width=5)
    d.text(((r[0] + r[2]) / 2, (r[1] + r[3]) / 2), label, fill='#ffffff', font=F, anchor='mm', align='center')
d.text((R(84, 3.5, 11, 7.9)[0] + 56, R(84, 3.5, 11, 7.9)[1] + 56), 'X', fill='#8a6a9a', font=F, anchor='mm')   # close button = code, corner stays plain
box(R(19, 17.4, 62, 62 * 135 / 510 * W / PH), '#5a2f7a', '1 TITLE PLATE')
box(R(10, 30.2, 80, 8.6), '#3a2050', '2 TEXT BAND')
for i, (x, y) in enumerate([(12.2, 41.5), (39.5, 41.5), (66.9, 41.5), (12.2, 57.5), (39.5, 57.5), (66.9, 57.5)]):
    box(R(x, y, 21.7, 14.5), '#4a2a62', f'3 CARD {i + 1}')
box(R(27.2, 75.6, 45.6, 8.8), '#c8902a', '4 BIG GOLD BUTTON', '#ffe7a8')
im.save('art/ref/RW1_reward_window_ref.jpg', quality=90)
print('art/ref/RW1_reward_window_ref.jpg', im.size, 'page', W, 'x', PH, 'bar', TOP)
