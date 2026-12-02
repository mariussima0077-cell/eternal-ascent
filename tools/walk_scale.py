# Scale pentru walk-ul unui monstru nou: corpul din cadrul 1 ≈ 360 px lățime sau 420 px înălțime (ca lizard / geode / lgolem)
# python3 tools/walk_scale.py art/105_coral_walk.png [W=360] [H=420]
import sys, numpy as np
sys.path.insert(0, 'tools'); from cut_free import key
a = key(sys.argv[1])[..., 3] > 120; H, W = a.shape; c = a[:H // 2, :W // 4]
ys, xs = np.where(c.any(1))[0], np.where(c.any(0))[0]
tw = float(sys.argv[2]) if len(sys.argv) > 2 else 360; th = float(sys.argv[3]) if len(sys.argv) > 3 else 420
print(round(min(tw / (xs.max() - xs.min()), th / (ys.max() - ys.min())), 3))
