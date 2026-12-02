# Referințele pentru petul de suport LUMI (#SP1-#SP4) și efectul dronei BLADE DASH (#DM1) – v0.197
from PIL import Image, ImageDraw, ImageFont
import os, sys
R = os.path.join(os.path.dirname(os.path.abspath(__file__)), '..')
def F(n): return ImageFont.truetype('/usr/share/fonts/truetype/dejavu/DejaVuSans-Bold.ttf', n)
def ref(name, title, labels, red=(), notes=(), bg=(0, 255, 0), side=None, cols=4, rows=2, cw=384, ch=512):
    W, H = 1536, 1024
    im = Image.new('RGB', (W, H), bg); d = ImageDraw.Draw(im)
    tc = (255, 255, 255) if bg == (0, 0, 0) else (0, 0, 0)
    d.rectangle([0, 0, W, 90], fill=(30, 26, 36)); d.text((24, 22), title, fill=(255, 220, 140), font=F(40))
    gx = 0
    if side:
        s = Image.open(os.path.join(R, side)).convert('RGB'); s.thumbnail((400, 560)); im.paste(s, (20, 130))
        d.rectangle([18, 128, 22 + s.width, 132 + s.height], outline=(255, 230, 120), width=4); gx = 460
    sc = (W - gx - 20) / (cols * cw)
    w, h = int(cw * sc), int(ch * sc)
    for i, l in enumerate(labels):
        c, r = i % cols, i // cols; x, y = gx + c * w, 160 + r * h
        col = (220, 0, 0) if i + 1 in red else tc
        d.rectangle([x, y, x + w, y + h], outline=col, width=6 if i + 1 in red else 3)
        d.text((x + 10, y + 6), str(i + 1), fill=col, font=F(38)); d.text((x + 10, y + h - 34), l, fill=col, font=F(22))
    for k, t in enumerate(notes): d.text((gx, 160 + rows * h + 14 + k * 30), t, fill=tc, font=F(24))
    im.save(os.path.join(R, 'art', 'ref', name), quality=90)
    print(name)
os.makedirs(os.path.join(R, 'art', 'ref'), exist_ok=True)
step = sys.argv[1] if len(sys.argv) > 1 else '1'
if step == '1':
    ref('SP1_lumi_concept_ref.jpg', '#SP1  SUPPORT PET CONCEPT – Lumi the Star Owl', ['1 READY, facing RIGHT', '2 wings open', '3 casting a star'], cols=3, rows=1, cw=512, ch=700,
        side='art/pet/P1_pet_concept.png', notes=['3 poses, same owl, same size, every pose inside its cell', 'style = the attached pet (same game)'])
    ref('DM1_blade_fx_ref.jpg', '#DM1  DRONE "BLADE DASH" slash effect – on BLACK', ['1 spark', '2 blade appears', '3 SLASH', '4 SLASH max', '5 cross cut', '6 fade', '7 sparks', '8 almost gone'],
        red=(3, 4), bg=(0, 0, 0), notes=['4 x 2 frames, each 384x512, effect only (no drone, no monster), centered in its cell', 'IMPACT = frames 3-4 (red), the cut goes from upper-left to lower-right'])
if step == '2':
    s = 'art/sp/lumi_pose1.png'
    ref('SP2_lumi_idle_ref.jpg', '#SP2  LUMI IDLE (hover loop) – facing RIGHT', ['wings up', 'wings mid', 'wings down', 'wings mid', 'wings up', 'wings mid', 'wings down', '= frame 1'],
        side=s, notes=['4 x 2 frames, each 384x512, same size and same height in every frame (hovering)', 'smooth flapping loop: frame 8 = frame 1, every frame inside its cell'])
    ref('SP3_lumi_attack_ref.jpg', '#SP3  LUMI ATTACK "STAR ORB" – facing RIGHT', ['ready', 'wings back', 'star grows', 'THROW', 'follow', 'wings back', 'recover', '= idle'],
        red=(4,), side=s, notes=['4 x 2 frames, each 384x512, same size as idle, enemy is far to the RIGHT', 'THROW = frame 4 (red): the star leaves the wings toward the right (small, near the owl)'])
    ref('SP4_star_orb_ref.jpg', '#SP4  STAR ORB projectile + impact – on BLACK', ['orb 1', 'orb 2', 'orb 3', 'orb 4', 'IMPACT', 'burst', 'sparkles', 'fade'],
        red=(5,), bg=(0, 0, 0), notes=['frames 1-4 = the flying star orb (loop, small trail to the LEFT, flies RIGHT)', 'frames 5-8 = the impact burst on the enemy (bigger), every frame centered in its cell'])
