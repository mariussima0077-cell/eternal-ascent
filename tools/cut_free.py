# Taie o planșă ChatGPT în care cadrele NU stau fix în grilă: separă fiecare rând după coloanele goale (verde),
# apoi pune fiecare cadru într-o celulă fixă CW×CH, cu centrul picioarelor la (AX, BASE) și mărit/micșorat la SCALE.
# Folosire: python3 tools/cut_free.py <planșa.png> <folder_ieșire> <rânduri> [scale|auto]
#   auto = aceeași înălțime a corpului ca idle (art/hero/f1_idle/0.png)
import sys, os
import numpy as np
from PIL import Image
CW, CH, AX, BASE = 768, 640, int(os.environ.get("AX", 300)), 598   # AX=420 pentru monștri care lovesc spre stânga
def key(path):
    # scoate verdele: alfa din cât de verde e pixelul, apoi „de-amestecă” culoarea (urmele semi-transparente rămân portocalii, nu galben-verzi)
    im = np.array(Image.open(path).convert('RGB')).astype(np.float32)
    r, g, b = im[..., 0], im[..., 1], im[..., 2]
    green = g - np.maximum(r, b)
    a = np.clip(1 - (green - 30) / 160, 0, 1)
    gr = g - r                                   # galben-verzui (strălucire pictată peste verde) → mai transparent
    if not os.environ.get('MON'):   # MON=1: monștri cu piele verde-oliv – nu face „galben-verzuiul” transparent
        a = np.where((gr > 0) & (g > b), a * np.clip(1 - gr / 90, 0, 1), a)
    ae = np.maximum(a, 0.05)[..., None]
    rgb = (im - (1 - ae) * np.array([0, 255, 0], np.float32)) / ae
    rgb[..., 1] = np.minimum(rgb[..., 1], np.maximum(rgb[..., 0], rgb[..., 2]))
    return np.dstack([np.clip(rgb, 0, 255), a * 255]).astype(np.uint8)
def body(cell):
    # picioarele = pixeli închiși (armura) din partea de jos a personajului; ignoră urmele luminoase
    a = cell[..., 3] > 120
    ys, xs = np.where(a)
    top, bot = ys.min(), ys.max()
    v = cell[..., :3].max(axis=2)
    low = a & (v < 150)
    low[: int(bot - (bot - top) * 0.28)] = False
    lx = np.where(low)[1]
    if not len(lx): lx = xs   # nimic închis jos (ex. doar cioburi de gheață) → mijlocul a tot
    hair = a & (cell[..., :3].min(axis=2) > 150)   # părul alb-argintiu = vârful capului
    hy = np.where(hair)[0]
    return np.median(lx), bot, (hy.min() if len(hy) else top)
def segments(rgba, rows):
    H = rgba.shape[0]; out = []
    for r in range(rows):
        band = rgba[r * H // rows:(r + 1) * H // rows]
        col = (band[..., 3] > 40).sum(axis=0) > 0
        x = 0; W = len(col)
        while x < W:
            if col[x]:
                s = x
                while x < W and (col[x] or col[x:x + 6].any()): x += 1
                if x - s > 40: out.append(band[:, s:x])
            x += 1
    return out
if __name__ == '__main__':
    # argumente: <planșa> <ieșire> <rânduri> [scale|auto] [cadru_ref=0] [grid]
    #  auto = aceeași înălțime ca idle, măsurată pe cadrul_ref (alege un cadru în poziția de idle)
    #  grid = planșa e o grilă corectă (ex. alergare): păstrează mișcarea sus-jos și înainte-înapoi din planșă,
    #         aceeași deplasare pentru toate cadrele (nu „lipește” fiecare cadru de pământ)
    src, out, rows = sys.argv[1], sys.argv[2], int(sys.argv[3])
    refi = int(sys.argv[5]) if len(sys.argv) > 5 else 0
    grid = len(sys.argv) > 6 and sys.argv[6] == 'grid'
    rgba = key(src)
    if grid:
        H, W = rgba.shape[:2]; cols = 4; cw, ch = W // cols, H // rows
        segs = [rgba[(i // cols) * ch:(i // cols + 1) * ch, (i % cols) * cw:(i % cols + 1) * cw] for i in range(cols * rows)]
    else:
        segs = segments(rgba, rows)
    os.makedirs(out, exist_ok=True)
    if len(sys.argv) > 4 and sys.argv[4] != 'auto': sc = float(sys.argv[4])
    else:
        ref = np.array(Image.open('art/02_hero_idle.png').convert('RGBA'))[:512, :384]; ref = key('art/02_hero_idle.png')[:512, :384]
        _, rb, rh = body(ref); _, sb, sh = body(segs[refi])
        sc = (rb - rh) / (sb - sh)
    print(len(segs), 'cadre, scale', round(sc, 3))
    if grid:
        cx0 = np.median([body(s)[0] for s in segs])
        rowbot = {r: max(body(segs[k])[1] for k in range(r * 4, r * 4 + 4)) for r in range(rows)}   # linia picioarelor pe fiecare rând
    for i, s in enumerate(segs):
        cx, bot, _ = body(s)
        if grid: cx, bot = cx0, (rowbot[0] if os.environ.get('ROW0') else rowbot[i // 4])   # ROW0=1: rândurile cu eroul în aer folosesc linia rândului de sus
        im = Image.fromarray(s); im = im.resize((round(im.width * sc), round(im.height * sc)), Image.LANCZOS)
        cell = Image.new('RGBA', (CW, CH), (0, 0, 0, 0))
        ox, oy = round(AX - cx * sc), round(BASE - bot * sc)
        cell.paste(im, (ox, oy), im)
        a = np.array(cell)[..., 3] > 40; ys, xs = np.where(a)
        cut = [n for n, v in (('L', xs.min() <= 0), ('R', xs.max() >= CW - 1), ('T', ys.min() <= 0)) if v]
        cell.save(f'{out}/{i}.png'); print(i, 'w', s.shape[1], 'cut:' + ''.join(cut) if cut else '')
