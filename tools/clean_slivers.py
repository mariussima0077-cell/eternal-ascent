# Scoate bucățile mici rupte din celula vecină (planșe ChatGPT): păstrează doar componentele mari / lipite de corp
# python3 tools/clean_slivers.py art/mon/lizard_attack [art/mon/...]
import sys, glob, numpy as np
from PIL import Image
from scipy import ndimage
for d in sys.argv[1:]:
    for f in sorted(glob.glob(d + '/*.png')):
        im = np.array(Image.open(f).convert('RGBA')); a = im[..., 3] > 20
        lab, n = ndimage.label(ndimage.binary_dilation(a, iterations=6))
        if n < 2: continue
        sizes = ndimage.sum(a, lab, range(1, n + 1)); big = sizes.max()
        kill = [i + 1 for i, s in enumerate(sizes) if s < big * .04]
        if kill:
            m = np.isin(lab, kill); im[m] = 0; Image.fromarray(im).save(f)
            print(f, 'removed', len(kill))
