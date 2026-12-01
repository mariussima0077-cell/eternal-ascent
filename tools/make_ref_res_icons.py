# Referința #R1 – iconițele resurselor + butoanele de jos (2x2 pe verde, fără ramă)
from PIL import Image, ImageDraw, ImageFont
F = '/usr/share/fonts/truetype/dejavu/DejaVuSans-Bold.ttf'
fb = ImageFont.truetype(F, 30); fs = ImageFont.truetype(F, 22)
c = Image.new('RGB', (1024 + 520, 1024), (30, 30, 36)); d = ImageDraw.Draw(c)
d.rectangle([0, 0, 1023, 1023], fill=(0, 255, 0))
lab = ['1 PET ESSENCE', '2 DRONE GEARS', '3 CHARACTER', '4 DUNGEONS']
for i, t in enumerate(lab):
    x, y = (i % 2) * 512, (i // 2) * 512
    d.rectangle([x + 2, y + 2, x + 509, y + 509], outline=(0, 110, 0), width=3)
    w = d.textlength(t, font=fb); d.text((x + 256 - w / 2, y + 460), t, font=fb, fill=(0, 0, 0))
def paste(p, x, y, s):
    im = Image.open(p).convert('RGBA'); k = s / max(im.size); im = im.resize((int(im.width * k), int(im.height * k)))
    c.paste(im, (x, y), im)
d.text((1044, 20), 'STYLE: same as these', font=fb, fill=(255, 214, 130))
paste('assets/ui/hero/hi_pets.webp', 1060, 70, 200); paste('assets/ui/hero/hi_drones.webp', 1290, 70, 200)
paste('assets/ui/hero/hi_gold.webp', 1060, 290, 200); paste('assets/ui/hero/hi_promo.webp', 1290, 290, 200)
d.text((1044, 520), 'for 3 CHARACTER:', font=fs, fill=(255, 255, 255))
paste('assets/ui/av_hero.webp', 1060, 555, 180)
d.text((1044, 760), 'for 4 DUNGEONS:', font=fs, fill=(255, 255, 255))
im = Image.open('assets/map_spire.jpg').convert('RGB'); im = im.crop((200, 100, 824, 724)).resize((200, 200)); c.paste(im, (1060, 795))
c.save('art/ref/R1_res_icons_ref.jpg', quality=88); print('ok')
