# Scale-ul unei planșe noi față de walk: înălțimea monstrului în cadrul 1 (celula 0) al planșei vs cadrul 1 al walk-ului
# python3 tools/mon_scale.py art/83_lizard_walk.png art/84_lizard_attack.png  → ex. 1.04
import sys, numpy as np
sys.path.insert(0, 'tools'); from cut_free import key
def h(path):
    a = key(path)[..., 3] > 120; H, W = a.shape; c = a[:H // 2, :W // 4]
    ys = np.where(c.any(1))[0]; return ys.max() - ys.min()
print(round(h(sys.argv[1]) / h(sys.argv[2]), 3))
