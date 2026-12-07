"""Refs for prompt #RW2 (6 missing reward icons): sketch 1536x1024 on green + a style strip of the existing icons."""
from PIL import Image, ImageDraw, ImageFont

FB = ImageFont.truetype('/usr/share/fonts/truetype/dejavu/DejaVuSans-Bold.ttf', 34)
FT = ImageFont.truetype('/usr/share/fonts/truetype/dejavu/DejaVuSans-Bold.ttf', 44)
NAMES = ['1 ENHANCE STONE', '2 ROULETTE TICKET', '3 SUMMON SCROLL', '4 EVENT TOKEN', '5 DIVINE ESSENCE', '6 AWAKENING STONE']

im = Image.new('RGB', (1536, 1024), '#00FF00')
d = ImageDraw.Draw(im)
d.text((768, 30), '#RW2 REWARD ICONS – 6 icons, ~300x300 each', fill='#003300', font=FT, anchor='mt')
for i, n in enumerate(NAMES):
    cx, cy = 256 + (i % 3) * 512, 330 + (i // 3) * 440
    d.rounded_rectangle((cx - 150, cy - 150, cx + 150, cy + 150), 30, outline='#006600', width=6)
    d.text((cx, cy + 185), n, fill='#003300', font=FB, anchor='mt')
im.save('art/ref/RW2_icons_ref.jpg', quality=90)

# style strip: the icons that already exist in the game
st = Image.new('RGB', (1200, 330), '#00FF00')
ds = ImageDraw.Draw(st)
ds.text((600, 14), '#RW2 STYLE – existing game icons (match this style)', fill='#003300', font=FB, anchor='mt')
for i, f in enumerate(['assets/ui/hero/hi_gold.webp', 'assets/ui/hero/hi_xp.webp', 'assets/ui/hero/hi_promo.webp', 'assets/ui/ic_gem.webp']):
    ic = Image.open(f).convert('RGBA')
    ic.thumbnail((240, 240))
    x, y = 60 + i * 285 + (240 - ic.width) // 2, 70 + (240 - ic.height) // 2
    st.paste(ic, (x, y), ic)
st.save('art/ref/RW2_style_ref.jpg', quality=90)
print('ok')
