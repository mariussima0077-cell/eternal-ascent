# Referința #R2 – HUD-ul de luptă (bara de sus, placa de stage, barele HP) pe verde, golurile barelor tot verzi
from PIL import Image, ImageDraw, ImageFont
F = '/usr/share/fonts/truetype/dejavu/DejaVuSans-Bold.ttf'
fb = ImageFont.truetype(F, 28); fs = ImageFont.truetype(F, 20)
W, H = 1536, 1024
c = Image.new('RGB', (W, H), (0, 255, 0)); d = ImageDraw.Draw(c)
GO = (120, 80, 10); DK = (40, 30, 50)
def lab(x, y, t): d.text((x, y), t, font=fb, fill=(0, 0, 0))
# 1 top bar
d.rounded_rectangle([60, 40, 1476, 250], 40, outline=GO, width=8, fill=DK)
d.ellipse([90, 55, 270, 235], outline=GO, width=8, fill=(0, 255, 0))
d.rounded_rectangle([1130, 105, 1440, 185], 30, outline=GO, width=5, fill=(25, 20, 35))
d.text((300, 90), 'empty: name + level + power here', font=fs, fill=(220, 220, 220))
d.text((1150, 130), 'gold counter (empty)', font=fs, fill=(220, 220, 220))
d.text((110, 135), 'avatar\n(green)', font=fs, fill=(0, 0, 0))
lab(60, 260, '1 TOP BAR  (1416 x 210)')
# 2 stage plate
d.rounded_rectangle([560, 330, 976, 420], 45, outline=GO, width=6, fill=DK); lab(560, 430, '2 STAGE PLATE')
# 3 hero bar
d.rounded_rectangle([60, 520, 760, 600], 40, outline=GO, width=6, fill=(0, 255, 0))
d.rounded_rectangle([60, 615, 760, 660], 22, outline=(90, 120, 160), width=5, fill=(0, 255, 0))
lab(60, 670, '3 HERO BARS: HP (top) + SHIELD (bottom), inside GREEN')
# 4 monster bar
d.rounded_rectangle([860, 540, 1460, 600], 30, outline=GO, width=5, fill=(0, 255, 0)); lab(860, 610, '4 MONSTER HP BAR, inside GREEN')
# 5 boss bar
d.rounded_rectangle([60, 790, 1460, 880], 45, outline=GO, width=8, fill=(0, 255, 0))
d.polygon([(60, 835), (20, 800), (20, 870)], fill=GO); d.polygon([(1460, 835), (1500, 800), (1500, 870)], fill=GO)
d.rounded_rectangle([60, 895, 1460, 935], 20, outline=(90, 120, 160), width=5, fill=(0, 255, 0))
lab(60, 950, '5 BOSS HP BAR + SHIELD bar under it, inside GREEN')
c.save('art/ref/R2_hud_ref.jpg', quality=90); print('ok')
