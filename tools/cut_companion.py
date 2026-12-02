# Taie pozele #CG1-#CG3 (ChatGPT, fond verde) în iconițe transparente → assets/ui/cg/
import os
import numpy as np
from PIL import Image
R = os.path.join(os.path.dirname(os.path.abspath(__file__)), '..')
OUT = os.path.join(R, 'assets', 'ui', 'cg')
os.makedirs(OUT, exist_ok=True)

def key(a):
    a = a.astype(np.float32)
    r, g, b = a[..., 0], a[..., 1], a[..., 2]
    m = np.maximum(r, b)
    k = g - m                                   # cât de „verde” e pixelul
    al = np.clip((90 - k) / 60, 0, 1)           # >90 = fond, <30 = plin
    # doar verdele LEGAT de marginea celulei e fond (orb-ul verde HP rămâne întreg)
    from scipy import ndimage
    lab, _ = ndimage.label(k > 30)
    edge = set(np.unique(np.concatenate([lab[0], lab[-1], lab[:, 0], lab[:, -1]]))) - {0}
    pure = (r < 50) & (b < 50) & (g > 215)
    for i in range(1, lab.max() + 1):           # găurile închise (ex. inelul zgărzii): verde curat = tot fond
        if i in edge: continue
        mk = lab == i
        if pure[mk].mean() > .6: edge.add(i)
    bg = np.isin(lab, list(edge))
    bg = ndimage.binary_dilation(bg, iterations=2) & (k > 10)
    al = np.where(bg, al, 1.0)
    g2 = np.where((k > 0) & bg, np.minimum(g, m + 8), g)   # scoate tenta verde de pe margini
    out = np.dstack([r, g2, b, al * 255]).clip(0, 255).astype(np.uint8)
    return out

def cut(src, cols, rows, names, size, pad=.04, d='companion', out=None):
    im = np.array(Image.open(os.path.join(R, 'art', d, src)).convert('RGB'))
    H, W = im.shape[:2]
    cw, ch = W / cols, H / rows
    for i, n in enumerate(names):
        c, r = i % cols, i // cols
        cell = key(im[int(r * ch):int((r + 1) * ch), int(c * cw):int((c + 1) * cw)])
        ys, xs = np.where(cell[..., 3] > 40)
        y0, y1, x0, x1 = ys.min(), ys.max() + 1, xs.min(), xs.max() + 1
        crop = Image.fromarray(cell[y0:y1, x0:x1])
        s = max(crop.size)
        sc = size * (1 - 2 * pad) / s
        crop = crop.resize((max(1, round(crop.width * sc)), max(1, round(crop.height * sc))), Image.LANCZOS)
        o = Image.new('RGBA', (size, size), (0, 0, 0, 0))
        o.paste(crop, ((size - crop.width) // 2, (size - crop.height) // 2), crop)
        os.makedirs(out or OUT, exist_ok=True); o.save(os.path.join(out or OUT, n + '.webp'), quality=90, method=6)
        print(n, o.size)

cut('CG1_slot_icons.png', 3, 2, ['cg_collar', 'cg_claws', 'cg_talis', 'cg_core', 'cg_cannon', 'cg_chip'], 192)
cut('CG2_soul_orbs.png', 4, 2, ['orb_atkPct', 'orb_hpPct', 'orb_defPct', 'orb_crit', 'orb_critDmg', 'orb_petDmg', 'orb_droneDmg', 'orb_spd'], 128)
cut('CG3_feature_icons.png', 3, 2, ['cgi_gear', 'cgi_dust', 'cgi_forge', 'cgi_synth', 'cgi_auto', 'cgi_bond'], 160)

# v0.197: #SP5 – iconițele dragonului, ale lui Lumi și BLADE DASH → assets/ui/sp/
cut('SP5_icons.png', 3, 2, ['sp_ember', 'sp_blade', 'sp_star', 'sp_lumi', 'sp_drgemb', 'sp_support'], 160, d='sp', out=os.path.join(R, 'assets', 'ui', 'sp'))
