"""Pune în index.html foile eroului ★1 / ★2 refăcute (după build_hero_b1.py / build_hero_s2.py + trim_sheet.py):
cadrele (JSON), box-ul tăieturii și HVIS_PRE. Folosire: python3 tools/apply_hero_skins.py CROP_B1 CROP_S2  (crop = x0,y0,w,h din trim_sheet)"""
import json, sys, re
from PIL import Image
CW, CH = 384, 320
def box_js(c): x0, y0, w, h = c; return f"(b=>({{x:b.x+b.w*{x0/CW:.5f},y:b.y+b.h*{y0/CH:.5f},w:b.w*{w/CW:.5f},h:b.h*{h/CH:.5f}}}))(HERO_SKINS[0].box)"
def hvis(sheet, c, idx0):
    im = Image.open(sheet); cols = 10; w, h = c[2], c[3]; i = idx0
    cell = im.crop(((i % cols) * w, (i // cols) * h, (i % cols + 1) * w, (i // cols + 1) * h)).getchannel('A').point(lambda v: 255 if v > 20 else 0).getbbox()
    return [round(cell[0] / w, 4), round(cell[1] / h, 4), round(cell[2] / w, 4), round(cell[3] / h, 4)]
cb = [int(x) for x in sys.argv[1].split(',')]; cs = [int(x) for x in sys.argv[2].split(',')]
s = open('index.html').read(); lines = s.split('\n')
b1 = json.load(open('/tmp/b1main.json')); b1.pop('sheet', None); b1['sheet'] = 'assets/hero_b1t.webp'; b1 = {'sheet': b1.pop('sheet'), **b1}
k1 = json.load(open('/tmp/b1sk.json'))
s2 = json.load(open('/tmp/s2main.json')); s2 = {'sheet': 'assets/hero_s2t.webp', **s2}
k2 = json.load(open('/tmp/s2sk.json')); k2.update(sheet='assets/hero_s2_sk.webp', name='CRIMSON WAVE', fxs=[{'at': k2['hits'][0], 'k': 'wave'}, {'at': k2['hits'][1], 'k': 'wave'}])
def ult_js(k, extra):
    k = dict(k); k.update(extra); return json.dumps(k)[:-1] + ', "box": HERO_SKINS[0].box}'
n = 0
for i, L in enumerate(lines):
    if L.startswith('HERO_SKINS.push(Object.assign({"sheet": "assets/hero_b1t.webp"'):
        com = L[L.index(');   //'):] if ');   //' in L else ');'
        lines[i] = 'HERO_SKINS.push(Object.assign(' + json.dumps(b1) + ',{box:' + box_js(cb) + ',abox:HERO_SKINS[0].box,drawnIdle:true,ult:' + ult_js(k1, {'fxs': [{"at": 8, "f0": 0, "k": "arc"}, {"at": 13, "f0": 8, "k": "ground"}], 'name': 'WHIRLWIND SLASH'}) + '}))' + com[1:]; n += 1
    elif L.startswith('HERO_SKINS.push(Object.assign(') and '"sheet": "assets/hero_s2t.webp"' in L:
        lines[i] = 'HERO_SKINS.push(Object.assign(' + json.dumps(s2) + ',{box:' + box_js(cs) + ',abox:HERO_SKINS[0].box,drawnIdle:true,ult:' + ult_js(k2, {}) + '}));'; n += 1
assert n == 2, n
s = '\n'.join(lines)
hb, hs = hvis('assets/hero_b1t.webp', cb, b1['idle'][0]), hvis('assets/hero_s2t.webp', cs, s2['idle'][0])
s = re.sub(r'"assets/hero_s2t\.webp":\[[^\]]*\]', f'"assets/hero_s2t.webp":{json.dumps(hs).replace(" ","")}', s, 1)
s = re.sub(r'"assets/hero_b1t\.webp":\[[^\]]*\]', f'"assets/hero_b1t.webp":{json.dumps(hb).replace(" ","")}', s, 1)
open('index.html', 'w').write(s); print('ok', hb, hs)
