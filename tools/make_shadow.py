"""Umbra eroului pentru SOUL TRIAL (Awakening) + pozele de pe pagina AWAKENING, din foile eroilor refăcuți (v0.293).
python3 tools/make_shadow.py  → assets/shadow_hero_b1t.webp, assets/shadow_hero_s2t.webp, assets/ui/awn/hero_s1..5.webp"""
import json, re, numpy as np
from PIL import Image
def shadow(src, dst):
    a = np.array(Image.open(src).convert('RGBA')).astype(np.float32)
    lum = (a[..., 0] * .3 + a[..., 1] * .59 + a[..., 2] * .11) / 255
    out = np.dstack([18 + lum * 150, 6 + lum * 70, 34 + lum * 190, a[..., 3]])   # mov-negru, ca umbra veche
    Image.fromarray(np.clip(out, 0, 255).astype(np.uint8), 'RGBA').save(dst, quality=85, method=6); print(dst)
def portrait(sheet, cols, cw, ch, idx, dst):
    im = Image.open(sheet); c = im.crop(((idx % cols) * cw, (idx // cols) * ch, (idx % cols + 1) * cw, (idx // cols + 1) * ch))
    c = c.crop(c.getchannel('A').point(lambda v: 255 if v > 10 else 0).getbbox())
    k = min(389 / c.width, 500 / c.height); c = c.resize((round(c.width * k), round(c.height * k)), Image.LANCZOS)
    out = Image.new('RGBA', (409, 520)); out.alpha_composite(c, ((409 - c.width) // 2, 510 - c.height)); out.save(dst, quality=90, method=6); print(dst)
shadow('assets/hero_b1t.webp', 'assets/shadow_hero_b1t.webp'); shadow('assets/hero_s2t.webp', 'assets/shadow_hero_s2t.webp')
b1 = Image.open('assets/hero_b1t.webp'); s2 = Image.open('assets/hero_s2t.webp')
portrait('assets/hero_b1t.webp', 10, b1.width // 10, b1.height // 12, 0, 'assets/ui/awn/hero_s1.webp')
for k in range(2, 6): portrait('assets/hero_s2t.webp', 10, s2.width // 10, s2.height // 12, 0, f'assets/ui/awn/hero_s{k}.webp')
