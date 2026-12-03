# OUTPOST (3 dec 2026): taie pozele ChatGPT din art/outpost/ în pozele jocului.
# python3 tools/cut_outpost.py [base] [icons] [fx] [tanks]
#   base  : #OP1 (3×2 de 512, 5 clădiri, verde) → assets/op_base.webp (5 cadre pe un rând, aceeași cutie, jos aliniat)
#   icons : #OP10 (4×2 de 384×512, verde)       → assets/ui/op/ic_<nume>.webp (192×192)
#   fx    : #OP8 / #OP9 (4×2, negru)            → assets/fx_opboom.webp, assets/fx_opproj.webp (4×2 de 192×256)
#   tanks : #OP3-#OP7 (4×2 de 384×512, verde)  → assets/op_tank.webp (5 rânduri × 8 cadre, aceeași cutie, jos aliniat)
import os, sys
import numpy as np
from PIL import Image
from scipy import ndimage
R = os.path.join(os.path.dirname(os.path.abspath(__file__)), '..')
A = lambda *p: os.path.join(R, *p)

def key(cell, main=True, protect=None):
    """Fondul verde legat de margini devine transparent; cristalul verde de heal (mai deschis) rămâne."""
    a = cell.astype(np.float32); r, g, b = a[..., 0], a[..., 1], a[..., 2]
    m = np.maximum(r, b); k = g - m
    al = np.clip((90 - k) / 60, 0, 1)
    bgc = ((k > 30) & ~protect) if protect is not None else ((g > 232) & (m < 45))                       # verde de fond (nu cristalul verde-deschis cu r/b mari)
    lab, _ = ndimage.label(bgc)
    edge = set(np.unique(np.concatenate([lab[0], lab[-1], lab[:, 0], lab[:, -1]]))) - {0}
    pure = (r < 50) & (b < 50) & (g > 215)
    for i in range(1, lab.max() + 1):
        if i not in edge and pure[lab == i].mean() > .3: edge.add(i)
    bg = ndimage.binary_dilation(np.isin(lab, list(edge)), iterations=2) & (k > 10)
    al = np.where(bg, al, 1.0); g2 = np.where((k > 0) & bg, np.minimum(g, m + 8), g)
    if protect is not None: bg = bg & ~protect
    near = ndimage.binary_dilation(bg, iterations=10) & ~bg & (m > 80) & (k > 10)   # strălucirile (albastru / alb / portocaliu) peste verde: fără tentă verde
    g2 = np.where(near, np.minimum(g2, m), g2); al = np.where(near, np.minimum(al, np.clip(m / 200 + .25, 0, 1)), al)
    out = np.dstack([r, g2, b, al * 255]).clip(0, 255).astype(np.uint8)
    # doar corpul principal: bucățile desprinse (vârfuri din celula vecină) dispar
    ob, n = ndimage.label(out[..., 3] > 30)
    if main and n > 1:
        sizes = ndimage.sum(np.ones_like(ob), ob, range(1, n + 1)); big = ob == (np.argmax(sizes) + 1)
        near = ndimage.binary_dilation(big, iterations=14); keep = np.zeros_like(big)
        for i in range(1, n + 1):
            m_ = ob == i
            if (m_ & near).any(): keep |= m_
        keep = ndimage.binary_dilation(keep, iterations=2); out[..., 3] = np.where(keep, out[..., 3], 0)
    return out

def cells(path, cols, rows, n=None):
    a = np.array(Image.open(path).convert('RGB')); H, W = a.shape[:2]; cw, ch = W // cols, H // rows
    out = [a[r * ch:(r + 1) * ch, c * cw:(c + 1) * cw] for r in range(rows) for c in range(cols)]
    return out[:n] if n else out

def objcells(path, cols, rows, n):
    """Clădiri care ies din celula lor: decupare pe toată poza, fiecare bucată merge la celula centrului ei."""
    k = key(np.array(Image.open(path).convert('RGB')), False); H, W = k.shape[:2]; cw, ch = W // cols, H // rows
    ob, nn = ndimage.label(ndimage.binary_dilation(k[..., 3] > 30, iterations=1)); out = []
    cen = ndimage.center_of_mass(np.ones_like(ob), ob, range(1, nn + 1)); size = ndimage.sum(np.ones_like(ob), ob, range(1, nn + 1))
    for ci in range(n):
        r, c = divmod(ci, cols); m = np.zeros((H, W), bool)
        for i, ((cy, cx), sz) in enumerate(zip(cen, size)):
            if sz > 400 and int(cy // ch) == r and int(cx // cw) == c: m |= ob == i + 1
        f = k.copy(); f[..., 3] = np.where(m, f[..., 3], 0); ys, xs = np.where(f[..., 3] > 30)
        y0, x0 = max(0, ys.min() - 40), max(0, xs.min() - 40); out.append(f[y0:y0 + 620, x0:x0 + 620])
    # aceeași mărime pentru toate (padding), jos aliniat
    S = max(max(o.shape[0] for o in out), max(o.shape[1] for o in out)); res = []
    for o in out:
        ys, xs = np.where(o[..., 3] > 30); b = ys.max(); cx = (xs.min() + xs.max()) // 2
        z = np.zeros((S, S, 4), np.uint8); dy, dx = S - 10 - b, S // 2 - cx
        y0, x0 = max(0, dy), max(0, dx); y1, x1 = min(S, dy + o.shape[0]), min(S, dx + o.shape[1])
        z[y0:y1, x0:x1] = o[y0 - dy:y1 - dy, x0 - dx:x1 - dx]; res.append(z)
    return res

def strip(frames, fh, pad=4):
    """Aceeași cutie pentru toate cadrele (uniunea), jos aliniat; returnează (Image, fw, fh)."""
    al = np.max([f[..., 3] for f in frames], axis=0); ys, xs = np.where(al > 30)
    y0, y1, x0, x1 = max(0, ys.min() - pad), ys.max() + pad, max(0, xs.min() - pad), xs.max() + pad
    sc = fh / (y1 - y0); fw = round((x1 - x0) * sc)
    im = Image.new('RGBA', (fw * len(frames), fh))
    for i, f in enumerate(frames): im.paste(Image.fromarray(f[y0:y1, x0:x1]).resize((fw, fh), Image.LANCZOS), (i * fw, 0))
    return im, fw, fh

def fx(src, dst):
    a = np.array(Image.open(src).convert('RGB')).astype(np.float32); H, W = a.shape[:2]; cw, ch = W // 4, H // 2
    yy, xx = np.mgrid[0:ch, 0:cw]; fade = np.clip(np.minimum.reduce([yy, xx, ch - 1 - yy, cw - 1 - xx]) / 20, 0, 1)
    out = Image.new('RGBA', (4 * 192, 2 * 256))
    for r in range(2):
        for c in range(4):
            cell = a[r * ch:(r + 1) * ch, c * cw:(c + 1) * cw] * fade[..., None]; mx = cell.max(axis=2)
            alp = np.clip((mx - 10) * 1.12, 0, 255); rgb = np.where(mx[..., None] > 0, cell / np.maximum(mx[..., None], 1) * 255, 0)
            out.paste(Image.fromarray(np.dstack([rgb, alp]).clip(0, 255).astype(np.uint8), 'RGBA').resize((192, 256), Image.LANCZOS), (c * 192, r * 256))
    out.save(dst, quality=88, method=6); print(os.path.basename(dst), 'ok')

what = sys.argv[1:] or ['icons', 'fx']   # 'base' (#OP1) scos: Marius nu a vrut baza
if 'base' in what:
    fr = objcells(A('art/outpost/OP1_bases.png'), 3, 2, 5)
    im, fw, fh = strip(fr, 300); im.save(A('assets/op_base.webp'), quality=90, method=6); print('op_base', fw, fh, 'ar', round(fw / fh, 4))
if 'icons' in what:
    os.makedirs(A('assets/ui/op'), exist_ok=True)
    for name, c in zip(['core', 'outpost', 'cannon', 'laser', 'rockets', 'plasma', 'heal', 'shield'], cells(A('art/outpost/OP10_icons.png'), 4, 2)):
        k = key(c); ys, xs = np.where(k[..., 3] > 30); s = max(ys.max() - ys.min(), xs.max() - xs.min()) + 8
        cy, cx = (ys.max() + ys.min()) // 2, (xs.max() + xs.min()) // 2
        o = np.zeros((s, s, 4), np.uint8); y0, x0 = cy - s // 2, cx - s // 2
        sl = k[max(0, y0):y0 + s, max(0, x0):x0 + s]; o[max(0, -y0):max(0, -y0) + sl.shape[0], max(0, -x0):max(0, -x0) + sl.shape[1]] = sl
        Image.fromarray(o).resize((192, 192), Image.LANCZOS).save(A(f'assets/ui/op/ic_{name}.webp'), quality=90, method=6)
    print('icons ok')
if 'fx' in what:
    fx(A('art/outpost/OP8_boom.png'), A('assets/fx_opboom.webp'))
    fx(A('art/outpost/OP9_proj.png'), A('assets/fx_opproj.webp'))
if 'tanks' in what:
    rows = []
    for t in range(5):
        p = A(f'art/outpost/OP{3 + t}_tank{t + 1}_fire.png')
        cs = cells(p, 4, 2); a = cs[0].astype(np.int16); k0 = a[..., 1] - np.maximum(a[..., 0], a[..., 2])
        # cristalul verde de heal: ce e verde în cadrul 1 dar NU e fond (cu cheia strictă) → protejat în toate cadrele
        st = ndimage.binary_erosion(key(cs[0], False)[..., 3] > 128, iterations=3); lb, nb = ndimage.label(st & (k0 > 40))
        sz = np.array(ndimage.sum(np.ones_like(lb), lb, range(1, nb + 1))); ys_, xs_ = np.where(st); xl = xs_.min() + .35 * (xs_.max() - xs_.min())
        cxs = [c[1] for c in ndimage.center_of_mass(np.ones_like(lb), lb, range(1, nb + 1))]; sz = np.where(np.array(cxs) < xl, sz, 0); cry = ndimage.binary_dilation(lb == (np.argmax(sz) + 1), iterations=4)
        def anchor(c):   # colțul din spate-jos al șenilelor (se mută cu tancul când trage)
            m_ = key(c, False)[..., 3] > 128; ys, xs = np.where(m_); yb = ys.max(); band = xs[ys > yb - 40]; return yb, band.min()
        a0 = anchor(cs[0]); fr = []
        for c in cs:
            ay, ax = anchor(c); pm = ndimage.shift(cry.astype(np.uint8), (ay - a0[0], ax - a0[1]), order=0) > 0
            fr.append(key(c, True, ndimage.binary_dilation(pm, iterations=3)))
        rows.append(fr)
    # o singură scară pentru toate (tancurile mai mari rămân mai mari), jos aliniate, centrate pe orizontală
    boxes = []
    for r in rows:
        al = np.max([f[..., 3] for f in r], axis=0); ys, xs = np.where(al > 30); boxes.append((ys.min(), ys.max(), xs.min(), xs.max()))
    MH = max(b[1] - b[0] for b in boxes) + 8; MW = max(b[3] - b[2] for b in boxes) + 8; FH = 220; sc = FH / MH; FW = round(MW * sc)
    sheet = Image.new('RGBA', (FW * 8, FH * 5))
    for t, (r, (y0, y1, x0, x1)) in enumerate(zip(rows, boxes)):
        h, w = y1 - y0 + 8, x1 - x0 + 8; th, tw = round(h * sc), round(w * sc)
        for i, f in enumerate(r):
            fr = Image.fromarray(f[max(0, y0 - 4):y1 + 4, max(0, x0 - 4):x1 + 4]).resize((tw, th), Image.LANCZOS)
            sheet.paste(fr, (i * FW + (FW - tw) // 2, t * FH + FH - th))
    sheet.save(A('assets/op_tank.webp'), quality=90, method=6); print('op_tank', FW, FH, 'ar', round(FW / FH, 4), [(b[1]-b[0], b[3]-b[2]) for b in boxes])
