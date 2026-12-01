# Planșa jocului unui monstru: art/mon/<nume>_<anim>/0-7.png (768×640) → assets/mon_<nume>.webp, 8 coloane × N rânduri de 480×400
# python3 tools/build_mon_sheet.py wolf walk attack die
import sys
from PIL import Image
name, anims = sys.argv[1], sys.argv[2:]
CW, CH = 480, 400
sheet = Image.new('RGBA', (CW * 8, CH * len(anims)), (0, 0, 0, 0))
for r, an in enumerate(anims):
    for i in range(8):
        im = Image.open(f'art/mon/{name}_{an}/{i}.png').convert('RGBA').resize((CW, CH), Image.LANCZOS)
        sheet.paste(im, (i * CW, r * CH))
sheet.save(f'assets/mon_{name}.webp', quality=88, method=6)
print(name, sheet.size)
