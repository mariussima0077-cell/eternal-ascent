"""Awakening: planșa de REFERINȚĂ pentru re-desenarea eroului (aceleași 8 cadre, alt costum).
python3 tools/aw_reskin_ref.py out.jpg "#AW7 – ★3 IDLE" frame0.png ... frame7.png
Se ia dreptunghiul comun al celor 8 cadre (aceeași tăietură pentru toate), se mărește cât încape în celula 384x512 (marjă 16 px),
grilă 4x2 pe verde #00FF00. Transformarea se scrie în out.json → tools/aw_reskin_cut.py o inversează."""
import sys, json
from PIL import Image, ImageDraw, ImageFont
out, label, frames = sys.argv[1], sys.argv[2], sys.argv[3:]
CW, CH, M = 384, 512, 16
F = [Image.open(p).convert('RGBA') for p in frames]; FW, FH = F[0].size
bb = [f.getbbox() for f in F if f.getbbox()]
x0, y0 = min(b[0] for b in bb), min(b[1] for b in bb); x1, y1 = max(b[2] for b in bb), max(b[3] for b in bb)
w, h = x1 - x0, y1 - y0; s = min((CW - 2*M) / w, (CH - 2*M - 30) / h)
sheet = Image.new('RGB', (CW * 4, CH * 2), (0, 255, 0))
ox = (CW - w * s) / 2; oy = CH - M - h * s
for k, f in enumerate(F):
    g = f.crop((x0, y0, x1, y1)).resize((round(w * s), round(h * s)), Image.LANCZOS)
    c, r = k % 4, k // 4; sheet.paste(g, (round(c * CW + ox), round(r * CH + oy)), g)
d = ImageDraw.Draw(sheet); fnt = ImageFont.truetype('/usr/share/fonts/truetype/dejavu/DejaVuSans-Bold.ttf', 20)
d.text((8, 4), label + ' – REFERENCE', fill=(0, 110, 0), font=fnt)
sheet.save(out, quality=92)
json.dump({'s': s, 'FW': FW, 'FH': FH, 'crop': [x0, y0, x1, y1], 'ox': ox, 'oy': oy, 'CW': CW, 'CH': CH}, open(out + '.json', 'w'))
print(out, 'scale %.3f' % s)
