# Referința #RB1 – cele 15 badge-uri de RANG (promotion), 3 coloane × 5 rânduri, pe verde – python3 tools/make_ref_rb1.py
from PIL import Image, ImageDraw, ImageFont
F = '/usr/share/fonts/truetype/dejavu/DejaVuSans-Bold.ttf'
fs = ImageFont.truetype(F, 16); ft = ImageFont.truetype(F, 22)
CL = ['Squire','Knight','Dragon Knight','Dragon Lord','Flame Warden','Crimson Paladin','Blood Templar','Inferno Knight',
      'Wyrmslayer','Dragon Sovereign','Ascendant','Eternal Guardian','Celestial Dragoon','Godslayer','Eternal Champion']
TIER = ['BRONZE', 'SILVER', 'GOLD', 'CRIMSON DRAGON', 'CELESTIAL']
COL = [(170, 100, 50), (180, 190, 210), (230, 180, 60), (200, 30, 40), (130, 100, 255)]
im = Image.new('RGB', (1024, 1536), (0, 255, 0)); d = ImageDraw.Draw(im)
d.text((24, 16), '#RB1 RANK BADGES - 15 badges, 3 per row, on pure green, NO TEXT', font=ft, fill=(0, 0, 0))
for i, n in enumerate(CL):
    r, c = divmod(i, 3); cx = 190 + c * 322; cy = 190 + r * 290
    s = 85 + c * 12
    d.polygon([(cx, cy - s), (cx + s * .9, cy - s * .65), (cx + s * .8, cy + s * .35), (cx, cy + s), (cx - s * .8, cy + s * .35), (cx - s * .9, cy - s * .65)], fill=COL[r], outline=(40, 20, 0))
    d.text((cx - 10 * (c + 1), cy - 8), '★' * 0 + str(c + 1), font=ft, fill=(0, 0, 0))
    w = d.textlength(n, font=fs); d.text((cx - w / 2, cy + s + 8), n, font=fs, fill=(0, 0, 0))
    if c == 0:
        d.text((10, cy - s - 30), f'row {r+1}: {TIER[r]}', font=fs, fill=(0, 0, 0))
im.save('art/ref/RB1_rank_badges_ref.jpg', quality=90)
print('ok')
