"""Pozele de pe pagina AWAKENING (assets/ui/awn/hero_s1..s5.webp) din cadrul 0 al fiecărei forme
+ aripile puse exact ca în joc (awWingSet / awWingAt din index.html). Rulare: python3 tools/aw_portraits.py"""
import json, re, os
from PIL import Image
ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
src = open(os.path.join(ROOT, 'index.html'), encoding='utf-8').read()
ANCH = json.loads(re.search(r'var AW_ANCH=(\{.*?\});', src).group(1))['assets/hero_f1.webp']
BOX = dict(w=1.392, h=1.3, x=-0.1037, y=-0.2567)
WINGS = {'small': dict(img='aw_wings_small', ar=339/291, h=.6, rx=.9, ry=.93, ox=0, oy=.15),
         'fire': dict(img='aw_wings_fire', ar=354/371, h=.76, rx=.9, ry=.9, ox=0, oy=.15),
         'gold': dict(img='aw_wings_gold', ar=343/422, h=.88, rx=.93, ry=.76, ox=0, oy=.13)}
FORMS = {1: ('hero_f1', None), 2: ('hero_s2', 'small'), 3: ('hero_v2', 'small'), 4: ('hero_s4', 'fire'), 5: ('hero_v3', 'gold')}
W, H = 530, 594            # cutia .knight (265 x 297) ×2
KAR = 297 / 265
for s, (sheet, wk) in FORMS.items():
    im = Image.open(os.path.join(ROOT, 'assets', sheet + '.webp')).convert('RGBA')
    cell = im.crop((0, 0, 480, 400))
    pad = 400
    cv = Image.new('RGBA', (W + 2 * pad, H + 2 * pad), (0, 0, 0, 0))
    if wk:
        Wd = WINGS[wk]; ww = Wd['h'] * Wd['ar'] / KAR
        wi = Image.open(os.path.join(ROOT, 'assets', Wd['img'] + '.webp')).convert('RGBA')
        fw = wi.width // 8; wf = wi.crop((0, 0, fw, wi.height))
        a = ANCH[0]; ax = BOX['x'] + a[0] * BOX['w'] + Wd['ox']; ay = BOX['y'] + a[1] * BOX['h'] + Wd['oy']
        L = (ax - Wd['rx'] * ww) * W; T = (ay - Wd['ry'] * Wd['h']) * H
        wf = wf.resize((round(ww * W), round(Wd['h'] * H)), Image.LANCZOS)
        cv.alpha_composite(wf, (pad + round(L), pad + round(T)))
    body = cell.resize((round(BOX['w'] * W), round(BOX['h'] * H)), Image.LANCZOS)
    cv.alpha_composite(body, (pad + round(BOX['x'] * W), pad + round(BOX['y'] * H)))
    bb = cv.getchannel('A').point(lambda v: 255 if v > 20 else 0).getbbox()
    out = cv.crop((bb[0] - 8, bb[1] - 8, bb[2] + 8, bb[3] + 8))
    out.thumbnail((470, 520), Image.LANCZOS)
    out.save(os.path.join(ROOT, 'assets', 'ui', 'awn', f'hero_s{s}.webp'), quality=90, method=6)
    print(s, sheet, wk, out.size)
