# Desface o planșă „pack” (mai multe poze ChatGPT puse una sub alta, copiate dintr-o singură conversație) în pozele ei.
# python3 tools/split_pack.py art/new9/pack_skel.png 120_skel_concept 121_skel_walk 122_skel_attack 123_skel_death  → art/<nume>.png
# Un nume „-” = sare peste poza aceea. Înălțimea fiecărei poze = 1024 (implicit) sau H=... în mediu.
import sys, os
from PIL import Image
im = Image.open(sys.argv[1]).convert('RGB'); H = int(os.environ.get('H', 1024)); y = 0
for n in sys.argv[2:]:
    if n != '-': im.crop((0, y, im.width, y + H)).save(f'art/{n}.png'); print(n)
    y += H
