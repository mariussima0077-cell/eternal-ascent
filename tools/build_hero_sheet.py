# Pune cadrele eroului (art/hero/f1_*) într-o singură planșă pentru joc: 8 coloane × 7 rânduri
# rând 0 idle, 1 alergare, 2 atac simplu, 3 double attack, 4 triple attack. Celule 480×400 (cadrele de 768×640 micșorate ×0,625).
import sys
from PIL import Image
form = sys.argv[1] if len(sys.argv) > 1 else 'f1'
rows = ['idle', 'run', 'atk1', 'double', 'triple', 'bsk', 'ko', 'atkA1', 'atkA2']   # rândurile 7-8 = atacul de bază în 16 cadre (#A1, #A2, v0.166); rând 5 = BLOODFIRE BERSERK activare (#U3), rând 6 = lovit + KO (#11)
CW, CH = 480, 400
sheet = Image.new('RGBA', (CW * 8, CH * len(rows)), (0, 0, 0, 0))
for r, name in enumerate(rows):
    for i in range(8):
        f = Image.open(f'art/hero/{form}_{name}/{i}.png').resize((CW, CH), Image.LANCZOS)
        sheet.paste(f, (i * CW, r * CH))
out = f'assets/hero_{form}.webp'
sheet.save(out, 'WEBP', quality=88, method=6)
print(out, sheet.size)
