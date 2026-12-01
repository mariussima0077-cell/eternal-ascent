# Pune cadrele tăiate (cut_sheet.py) în celule 384×512 cu picioarele la y=407 și nasul la x=346 (ca petul formei 1).
# Folosire: python3 tools/pet_place.py /tmp/w2i art/pet/f2_idle SCALE FEET_Y NOSE_X
# FEET_Y / NOSE_X = unde stau picioarele / nasul în cadrele tăiate (cadrul „idle” al planșei), SCALE = mărire.
import sys, os
from PIL import Image
src, out, k, fy, nx = sys.argv[1], sys.argv[2], float(sys.argv[3]), float(sys.argv[4]), float(sys.argv[5])
os.makedirs(out, exist_ok=True)
for i in range(8):
    c = Image.open(f'{src}/{i}.png').convert('RGBA')
    c = c.resize((round(c.width * k), round(c.height * k)), Image.LANCZOS)
    cv = Image.new('RGBA', (384, 512)); cv.paste(c, (346 - round(nx * k), 407 - round(fy * k)), c)
    cv.save(f'{out}/{i}.png')
print(out, 'ok')
