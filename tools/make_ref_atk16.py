# v0.165: referințele pentru ATACUL DE BAZĂ în 16 cadre (#A1, #A2) – pozițiile din art/hero/f1_atk1
import sys
from PIL import Image, ImageDraw, ImageFont
F='/usr/share/fonts/truetype/dejavu/DejaVuSans-Bold.ttf'
def ref(out,title,poses,labels):
    cw,ch,pad=300,250,16; n=len(poses)
    W=pad+n*(cw+pad); H=70+ch+60
    im=Image.new('RGB',(W,H),(30,30,36)); d=ImageDraw.Draw(im)
    d.text((pad,18),title,font=ImageFont.truetype(F,26),fill=(255,214,120))
    for i,(p,l) in enumerate(zip(poses,labels)):
        x=pad+i*(cw+pad); g=Image.new('RGBA',(cw,ch),(0,255,0,255))
        s=Image.open(f'art/hero/f1_atk1/{p}.png').convert('RGBA').resize((cw,ch*0+int(640*cw/768)),Image.LANCZOS)
        g.alpha_composite(s,(0,ch-s.size[1])); im.paste(g.convert('RGB'),(x,70))
        d.text((x+8,70+ch+12),l,font=ImageFont.truetype(F,24),fill=(240,240,240))
    im.save(out,quality=92)
ref('art/ref/A1_atk_part1_ref.jpg','#A1  BASIC ATTACK PART 1 – poses 1, 2, 3, 4 → make 8 frames',[0,1,2,3],['POSE 1','POSE 2','POSE 3','POSE 4 = HIT'])
ref('art/ref/A2_atk_part2_ref.jpg','#A2  BASIC ATTACK PART 2 – poses 4, 5, 6, 7, 8 → make 8 frames',[3,4,5,6,7],['POSE 4','POSE 5','POSE 6','POSE 7','POSE 8'])
