"""Awakening: construiește foile eroului v2 / v3 din planșele ChatGPT redesenate.
python3 tools/aw_build_form.py v2   (planșele: art/aw/<v>/<rând>.png, rândurile: idle run atkA1 atkA2 double triple bsk ko ult0..ult4)
→ art/hero/<v>_<rând>/0-7.png (tools/aw_reskin_cut.py), assets/hero_<v>.webp (aceeași grilă ca hero_f1: 8x9, celule 480x400)
   și assets/hero_<v>_ult.webp (36 cadre, 8x5, celule 480x400). Rândul 2 (atk1 vechi, nefolosit) = cadrele v1."""
import sys, os, subprocess
from PIL import Image
v = sys.argv[1]; R = 'art/ref/aw_v2'
ROWS = ['idle', 'run', 'atk1', 'double', 'triple', 'bsk', 'ko', 'atkA1', 'atkA2']
def cut(row, old, n=8):
    src = f'art/aw/{v}/{row}.png'
    if not os.path.exists(src): print('LIPSEȘTE', src); return None
    out = f'art/hero/{v}_{row}'
    if not os.path.exists(f'{out}/{n-1}.png'):
        subprocess.run(['python3', 'tools/aw_reskin_cut.py', src, f'{R}/{row}.jpg.json', old, out, str(n)], check=True)
    return out
sheet = Image.new('RGBA', (480 * 8, 400 * 9))
for r, name in enumerate(ROWS):
    d = f'art/hero/f1_{name}' if name == 'atk1' else cut(name, f'art/hero/f1_{name}')
    if not d: d = f'art/hero/f1_{name}'
    for i in range(8): sheet.paste(Image.open(f'{d}/{i}.png').convert('RGBA').resize((480, 400), Image.LANCZOS), (i * 480, r * 400))
sheet.save(f'assets/hero_{v}.webp', 'WEBP', quality=88, method=6); print('assets/hero_%s.webp' % v)
# Wrath: 36 cadre 480x400 din art/hero/f1_ultall (vechi) → grupuri de 8
os.makedirs(f'art/hero/{v}_ultall', exist_ok=True)
ult = Image.new('RGBA', (480 * 8, 400 * 5))
for g in range(5):
    a = g * 8; n = min(8, 36 - a); tmp = f'art/hero/{v}_ult{g}'
    if not os.path.exists(f'art/aw/{v}/ult{g}.png'): print('LIPSEȘTE ult', g); src_dir = None
    else:
        old = f'/tmp/ultold{g}'; os.makedirs(old, exist_ok=True)
        for i in range(n): Image.open(f'art/hero/f1_ultall/{a+i}.png').save(f'{old}/{i}.png')
        if not os.path.exists(f'{tmp}/{n-1}.png'):
            subprocess.run(['python3', 'tools/aw_reskin_cut.py', f'art/aw/{v}/ult{g}.png', f'{R}/ult{g}.jpg.json', old, tmp, str(n)], check=True)
        src_dir = tmp
    for i in range(n):
        f = Image.open(f'{src_dir}/{i}.png' if src_dir else f'art/hero/f1_ultall/{a+i}.png').convert('RGBA')
        k = a + i; ult.paste(f, ((k % 8) * 480, (k // 8) * 400))
ult.save(f'assets/hero_{v}_ult.webp', 'WEBP', quality=88, method=6); print('assets/hero_%s_ult.webp' % v)
