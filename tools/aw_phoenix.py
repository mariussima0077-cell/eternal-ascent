"""PHOENIX JUDGEMENT (★5, Marius #AW74-#AW76): taie cele 3 planșe art/aw/phoenix/p1..p3.png (4x2, ca referința idle)
în 24 de cadre 480x400 pe aceeași grilă ca foaia eroului → assets/hero_v3_phx.webp (8x3).
Transformarea (scară + deplasare) se calculează O DATĂ, pe ultimul cadru din p3 (eroul în poziția normală, fără aripi),
față de cadrul idle vechi, și se aplică la toate – așa zborul (eroul ridicat) rămâne ridicat, nu e „lipit” de sol."""
import json, numpy as np
from PIL import Image
from scipy import ndimage
R = json.load(open('art/ref/aw_v2/idle.jpg.json')); x0, y0, x1, y1 = R['crop']; s = R['s']; FW, FH = R['FW'], R['FH']
def key(im):
    a = np.asarray(im).astype(np.float32); g = a[..., 1]; gd = g - np.maximum(a[..., 0], a[..., 2])
    a[..., 3] *= np.clip(1 - (gd - 25) / 80, 0, 1); a[..., 1] = np.clip(np.where(gd > 0, g - gd * .85, g), 0, 255); return Image.fromarray(a.astype(np.uint8))
def cell(S, k):
    c, r = k % 4, k // 4; kx, ky = S.size[0] / (R['CW'] * 4), S.size[1] / (R['CH'] * 2)
    C = key(S.crop((round(c*R['CW']*kx), round(r*R['CH']*ky), round((c+1)*R['CW']*kx), round((r+1)*R['CH']*ky))).resize((R['CW'], R['CH']), Image.LANCZOS))
    A = np.asarray(C).copy(); m = A[..., 3] > 40; lab, nn = ndimage.label(m)
    if nn:
        sz = ndimage.sum(m, lab, range(1, nn+1)); keep = np.isin(lab, [i+1 for i, v in enumerate(sz) if v >= max(40, sz.max()*.01)])
        A[..., 3] = np.where(keep, A[..., 3], 0)
    return Image.fromarray(A)
CWs, CHs = round(R['CW']/s), round(R['CH']/s); bx0, by0 = x0 - R['ox']/s, y0 - R['oy']/s; ax, ay = x0 + (x1-x0)/2, y1
def place(c, sc, dx, dy, q=Image.BILINEAR):
    P = c.resize((CWs, CHs), Image.LANCZOS).resize((max(1, round(CWs*sc)), max(1, round(CHs*sc))), q)
    F = Image.new('RGBA', (FW, FH)); F.paste(P, (round(ax + (bx0-ax)*sc + dx), round(ay + (by0-ay)*sc + dy)), P); return F
mask = lambda im: np.asarray(im.split()[3].resize((im.size[0]//4, im.size[1]//4))) > 60
sheets = [Image.open(f'art/aw/phoenix/p{i}.png').convert('RGBA') for i in (1, 2, 3)]
ref = cell(sheets[2], 7); mo = mask(Image.open('art/hero/f1_idle/0.png').convert('RGBA')); best = (-1, 1, 0, 0)
for sc in (.88, .91, .94, .97, 1, 1.03, 1.06):
    for dx in range(-40, 41, 4):
        for dy in range(-40, 41, 4):
            mn = mask(place(ref, sc, dx, dy)); v = (mn & mo).sum() / ((mn | mo).sum() or 1)
            if v > best[0]: best = (v, sc, dx, dy)
print('transform IoU %.2f scale %s dx %s dy %s' % best)
_, sc, dx, dy = (0, .97, 4, 8)   # aceeași transformare ca foaia idle ★5 (referința #AW74 = idle ★5): mai stabilă decât potrivirea pe un cadru
# fiecare planșă continuă din ultimul cadru al celei dinainte → potrivim primul cadru pe ultimul cadru (deja pus) al planșei precedente
T = [(sc, dx, dy)]
for j in (1, 2):
    # planșa 3 se termină cu eroul în poziția normală → o potrivim pe cadrul idle ★5 (aterizarea cade exact pe loc)
    prev = mask(Image.open('art/hero/v3_idle/0.png').convert('RGBA')) if j == 2 else mask(place(cell(sheets[j-1], 7), *T[-1]))
    b = (-1, 1, 0, 0); c0 = cell(sheets[j], 7 if j == 2 else 0)
    for s2 in (.9, .94, .97, 1, 1.03, 1.06, 1.1, 1.14, 1.18, 1.22):
        for ex in range(-72, 73, 6):
            for ey in range(-72, 73, 6):
                mn = mask(place(c0, s2, ex, ey)); v = (mn & prev).sum() / ((mn | prev).sum() or 1)
                if v > b[0]: b = (v, s2, ex, ey)
    print('planșa', j+1, 'IoU %.2f scale %s dx %s dy %s' % b); T.append(b[1:])
out = Image.new('RGBA', (480*8, 400*3))
for j, S in enumerate(sheets):
    for k in range(8):
        i = j*8 + k; out.paste(place(cell(S, k), *T[j], Image.LANCZOS).resize((480, 400), Image.LANCZOS), ((i % 8)*480, (i // 8)*400))
out.save('assets/hero_v3_phx.webp', 'WEBP', quality=88, method=6); print('assets/hero_v3_phx.webp', out.size)
