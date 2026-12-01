# Referința #G1 – ramele de grad ale echipamentului (4x2 pe verde, interiorul verde = gol)
from PIL import Image, ImageDraw, ImageFont
F = '/usr/share/fonts/truetype/dejavu/DejaVuSans-Bold.ttf'
fb = ImageFont.truetype(F, 28); fs = ImageFont.truetype(F, 22); ft = ImageFont.truetype(F, 34)
G = [('1 NORMAL', (195, 201, 209)), ('2 RARE', (61, 139, 255)), ('3 EPIC', (178, 92, 255)), ('4 LEGENDARY', (255, 184, 46)),
     ('5 MYTHIC', (255, 59, 59)), ('6 ASCENDED', (255, 79, 216)), ('7 TRANSCENDENT', None), ('8 EMPTY SLOT', (90, 70, 40))]
W = 1536; c = Image.new('RGB', (W + 420, 1024), (30, 30, 36)); d = ImageDraw.Draw(c)
d.rectangle([0, 0, W - 1, 1023], fill=(0, 255, 0))
rainbow = [(79, 240, 255), (255, 90, 216), (255, 225, 74)]
for i, (t, col) in enumerate(G):
    x, y = (i % 4) * 384, (i // 4) * 512
    d.rectangle([x + 2, y + 2, x + 381, y + 509], outline=(0, 110, 0), width=3)
    fx, fy, s = x + 37, y + 70, 310                     # rama pătrată 340x340
    for k in range(14):                                  # grosimea ramei
        cc = col if col else rainbow[(k // 5) % 3]
        if i == 7: cc = (60 + k * 3, 48 + k * 2, 30)
        d.rounded_rectangle([fx + k, fy + k, fx + s - k, fy + s - k], radius=40 - k, outline=cc, width=1)
    if 3 <= i <= 6:                                           # ornamente tot mai multe la gradele mari
        for (px, py) in [(fx, fy), (fx + s, fy), (fx, fy + s), (fx + s, fy + s)][: (2 if i == 3 else 4)]:
            r = 16 + (i - 3) * 3
            d.ellipse([px - r, py - r, px + r, py + r], fill=col or (255, 255, 255), outline=(255, 214, 120), width=3)
    w = d.textlength(t, font=fb); d.text((x + 192 - w / 2, y + 440), t, font=fb, fill=(0, 0, 0))
d.text((W + 20, 20), '#G1 RARITY FRAMES', font=ft, fill=(255, 214, 130))
d.text((W + 20, 70), 'STYLE: same as these', font=fb, fill=(255, 255, 255))
def paste(p, x, y, s, crop=None):
    im = Image.open(p).convert('RGBA')
    if crop: im = im.crop(crop)
    k = s / max(im.size); im = im.resize((int(im.width * k), int(im.height * k))); c.paste(im, (x, y), im)
paste('assets/ui/hero_pg2.webp', W + 30, 115, 380, (0, 120, 1024, 900))
d.text((W + 20, 520), 'item icons (go INSIDE):', font=fs, fill=(255, 255, 255))
for j, n in enumerate(['weapon', 'helm', 'armor', 'ring']):
    paste(f'assets/ui/it_{n}.webp', W + 20 + (j % 2) * 190, 560 + (j // 2) * 190, 170)
d.text((W + 20, 950), 'more grade = more ornate', font=fs, fill=(255, 214, 130))
c.save('art/ref/G1_rarity_frames_ref.jpg', quality=88); print('ok')
