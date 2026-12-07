"""Aceeași mărime în TOATE cadrele eroului (Marius, 7 dec 2026: „câteodată e mai mic, câteodată mai mare – și ★1 și ★2”).
SIFT față de idle cadrul 1 al aceluiași erou (fixscale din build_companions2): (1) toată animația după mediană dacă diferă ≥ 2 %,
(2) cadrele care sar > 4 % față de mediană. Corectează în loc cadrele tăiate de sheet_anim (/tmp/sheet_<nume>/f/), apoi
build_hero_b1.py / build_hero_s2.py le folosesc. KO (#B5 / #C5, din grid_cells): un singur factor pe toată planșa, din cadrele în picioare.
Folosire: python3 tools/fix_hero_scale.py   (după sheet_anim pe toate planșele, vezi build_hero_b1/s2)"""
import sys, os, glob, numpy as np
from PIL import Image
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import build_companions2 as C2
def ld(p): return np.array(Image.open(p).convert('RGBA')).astype(np.float32) / 255
def fix_dir(d, ref, cx, name):
    fs = sorted(glob.glob(f'/tmp/sheet_{d}/f/*.png')); fr = [ld(p) for p in fs]
    S = [C2.frame_scale(ref, f) for f in fr]; v = [s for s, n in S if s and n >= 25]
    med = float(np.median(v)) if len(v) >= 3 else 1.0; mk = med if abs(med - 1) >= .02 else 1.0; log = []
    for p, f, (s, n) in zip(fs, fr, S):
        k = 1 / mk
        if s and n >= 25 and abs(s / mk - 1) > .04: k = 1 / s; log.append(f'{os.path.basename(p)[:2]}:{s:.2f}')
        if abs(k - 1) > .005: Image.fromarray((C2._rescale(f, k, cx) * 255).astype(np.uint8), 'RGBA').save(p)
    print(f'{name}: mediana {med:.3f} → ×{1/mk:.3f}; cadre: {" ".join(log) or "-"}')
KO = {}
def main():
    for hero, dirs, kof in [('★1', ['B2_hero_base_idle', 'B3b', 'B4_hero_base_attack', 'B6'], 1.0), ('★2', ['C2', 'C3d', 'C4', 'C6'], 1 / 1.035)]:
        r0 = ld(f'/tmp/sheet_{dirs[0]}/f/01.png'); ref = C2._feat(r0); b = C2.box(r0); cx = (b[0] + b[2]) / 2
        for d in dirs: fix_dir(d, ref, cx, f'{hero} {d}')
        KO[hero] = (kof, cx); print(f'{hero} KO: ×{kof:.3f}')
if __name__ == '__main__': main()
