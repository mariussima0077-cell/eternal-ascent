# v0.170: taie o planșă #W (8 cadre 4×2) și o potrivește pe cadrele ultimate-ului (celule 480×400 din assets/hero_f1_ult.webp):
# scale + poziție găsite potrivind cadrul 1 pe START și cadrul 8 pe END (IoU pe alfa). Folosire: cut_ultbridge.py <planșa> <out> <START> <END>
import sys, os, numpy as np
from PIL import Image
sys.argv, args = sys.argv[:1], sys.argv[1:]
exec(open('tools/cut_free.py').read().split('def segments')[0])
src, out, A, B = args[0], args[1], int(args[2]), int(args[3])
im = np.array(Image.open(src).convert('RGB'))
dark = im.max(axis=2) < 60                     # liniile negre ale grilei → verde
for x in range(im.shape[1]):
    if dark[:, x].mean() > .6: im[:, max(0, x-3):x+4] = (0, 255, 0)
for y in range(im.shape[0]):
    if dark[y, :].mean() > .6: im[max(0, y-3):y+4, :] = (0, 255, 0)
Image.fromarray(im).save('/tmp/_wb.png'); rgba = key('/tmp/_wb.png')
H, W = rgba.shape[:2]; cw, ch = W // 4, H // 2
cells = [Image.fromarray(rgba[(i//4)*ch:(i//4+1)*ch, (i%4)*cw:(i%4+1)*cw]) for i in range(8)]
ult = Image.open('assets/hero_f1_ult.webp').convert('RGBA')
def ucell(i): c, r = i % 8, i // 8; return ult.crop((c*480, r*400, c*480+480, r*400+400))
def place(c, s, dx, dy):
    t = c.resize((round(c.width*s), round(c.height*s)), Image.LANCZOS); o = Image.new('RGBA', (480, 400), (0,0,0,0)); o.paste(t, (dx, dy), t); return o
def iou(a, b):
    a = np.array(a)[..., 3] > 120; b = np.array(b)[..., 3] > 120; return (a & b).sum() / max(1, (a | b).sum())
def fit(c, ref):
    # scale din înălțimea corpului (păr → picioare), apoi poziția căutată pe măști la 1/2 (rapid)
    r = np.array(ref)[..., 3] > 120
    best = (0, 1, 0, 0)
    for s in np.arange(.55, 1.10, .01):
        t = c.resize((round(c.width*s), round(c.height*s)), Image.LANCZOS)
        m = np.array(t)[..., 3] > 120; ys, xs = np.where(m); m = m[ys.min():ys.max()+1, xs.min():xs.max()+1]
        mh, mw = m.shape
        if mh > 400 or mw > 480: continue
        m2 = m[::2, ::2]; r2 = r[::2, ::2]; H2, W2 = r2.shape; h2, w2 = m2.shape
        for y in range(0, H2-h2+1):
            for x in range(0, W2-w2+1, 1):
                win = r2[y:y+h2, x:x+w2]; inter = (win & m2).sum()
                v = inter / (r2.sum() + m2.sum() - inter)
                if v > best[0]: best = (v, s, x*2 - xs.min(), y*2 - ys.min())
    return best
FEET = 373   # linia picioarelor în celulele 480×400 ale ultimate-ului
fa = fit(cells[0], ucell(A)); fb = fit(cells[7], ucell(B)); print('START', fa, 'END', fb)
os.makedirs(out, exist_ok=True)
for i, c in enumerate(cells):   # scale / poziție împărțite lin între START și END
    k = i / 7; s = fa[1] + (fb[1]-fa[1])*k; dx = round(fa[2] + (fb[2]-fa[2])*k); dy = round(fa[3] + (fb[3]-fa[3])*k)
    if os.environ.get('AIR'):   # în aer: scale / poziție trec lin de la START la END (fără lipit de pământ)
        k = i / 7; place(c, fa[1] + (fb[1]-fa[1])*k, round(fa[2] + (fb[2]-fa[2])*k), round(fa[3] + (fb[3]-fa[3])*k)).save(f'{out}/{i}.png'); continue
    o = place(c, fa[1], fa[2], fa[3])   # scale și poziția de la START (END doar pentru verificare)
    n = np.array(o); v = n[..., :3].max(axis=2); d = (n[..., 3] > 120) & (v < 150); fy = np.where(d)[0].max()
    o2 = Image.new('RGBA', o.size, (0, 0, 0, 0)); o2.paste(o, (0, (FEET - fy) if not os.environ.get('AIR') else 0), o); o2.save(f'{out}/{i}.png')   # AIR=1 (#W2, eroul în aer): fără lipit de pământ, poziția de la START pentru toate   # picioarele pe linia ultimate-ului
