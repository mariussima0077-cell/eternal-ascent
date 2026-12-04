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
def place(c, sc, dx, dy, q=Image.BILINEAR, ex=0):
    # ex = cât s-a lărgit celula în stânga/dreapta (× lățimea celulei) – vezi cellx
    W = round(CWs*(1+2*ex)); P = c.resize((W, CHs), Image.LANCZOS).resize((max(1, round(W*sc)), max(1, round(CHs*sc))), q)
    F = Image.new('RGBA', (FW, FH)); F.paste(P, (round(ax + (bx0-CWs*ex-ax)*sc + dx), round(ay + (by0-ay)*sc + dy)), P); return F
EX = 1.0
def cellx(S, k, keyed={}):
    # v0.268 (Marius: „sus, în aer, lipsește puțin din lama lui”): ce iese din pătratul lui (sabia, aripa, semiluna) nu mai e tăiat la marginea celulei:
    # luăm toate bucățile din planșă care au centrul în celula k (și pe cele care o ating) și le punem pe o celulă lărgită cu EX în stânga și în dreapta.
    if id(S) not in keyed:
        K = key(S.resize((R['CW']*4, R['CH']*2), Image.LANCZOS)); A = np.asarray(K).copy(); m = A[..., 3] > 40; lab, nn = ndimage.label(m)
        cen = ndimage.center_of_mass(m, lab, range(1, nn+1)); sz = ndimage.sum(m, lab, range(1, nn+1)); keyed[id(S)] = (A, lab, cen, sz)
    A, lab, cen, sz = keyed[id(S)]; c, r = k % 4, k // 4; CW, CH = R['CW'], R['CH']
    ids = [i+1 for i, (cy, cx) in enumerate(cen) if r*CH <= cy < (r+1)*CH and c*CW <= cx < (c+1)*CW and sz[i] >= 12]
    keep = np.isin(lab, ids); B = np.zeros_like(A); B[keep] = A[keep]
    x0 = round(c*CW - CW*EX); pad = np.zeros((2*CH, 4*CW + 2*round(CW*EX), 4), np.uint8); pad[:, round(CW*EX):round(CW*EX)+4*CW] = B
    out = pad[r*CH:(r+1)*CH, x0+round(CW*EX):x0+round(CW*EX)+round(CW*(1+2*EX))].copy()
    # unde desenul lui Marius e tăiat drept (semiluna care trece în pătratul vecin) – stingem lin marginea dreaptă, să nu se vadă o tăietură
    cols = (out[..., 3] > 120).sum(0); W = out.shape[1]
    for x in range(30, W-1):
        if cols[x] > 60 and cols[x+1] <= 2: out[:, x-29:x+1, 3] = (out[:, x-29:x+1, 3] * np.linspace(1, 0, 30)[None, :]).astype(np.uint8)
        if cols[x] > 60 and cols[x-1] <= 2 and x+30 < W: out[:, x:x+30, 3] = (out[:, x:x+30, 3] * np.linspace(0, 1, 30)[None, :]).astype(np.uint8)
    return Image.fromarray(out)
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
        i = j*8 + k; out.paste(place(cellx(S, k), *T[j], Image.LANCZOS, ex=EX).resize((480, 400), Image.LANCZOS), ((i % 8)*480, (i // 8)*400))
# ce iese din cadrul eroului (lama/semiluna foarte lungă) e tăiat de marginea cadrului din joc → îl stingem lin pe ultimii 36 px ai fiecărui cadru
O = np.asarray(out).copy(); ramp = np.linspace(1, 0, 36)
for cx in range(8): O[:, cx*480+444:cx*480+480, 3] = (O[:, cx*480+444:cx*480+480, 3] * ramp[None, :]).astype(np.uint8)
out = Image.fromarray(O)
out.save('assets/hero_v3_phx.webp', 'WEBP', quality=88, method=6); print('assets/hero_v3_phx.webp', out.size)
