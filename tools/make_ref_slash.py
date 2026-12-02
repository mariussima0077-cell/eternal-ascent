# v0.176.0: referința #A3 – tăietura de sus în jos (Discord: „taie în jos, dar efectul arată ca o împunsătură înainte”).
# Cadrele 1-8 = A1[4..7] + A2[0..3]; pe 2-7 o linie albă arată drumul dârei: de deasupra capului, peste umăr, în jos în fața lui.
from PIL import Image, ImageDraw, ImageFont
import math
F='/usr/share/fonts/truetype/dejavu/DejaVuSans-Bold.ttf'
src=[f'art/hero/f1_atkA1/{i}.png' for i in range(4,8)]+[f'art/hero/f1_atkA2/{i}.png' for i in range(0,4)]
cw,ch=384,320; top=60
im=Image.new('RGB',(cw*4,top+ch*2+40),(30,30,36)); d=ImageDraw.Draw(im)
d.text((12,14),'#A3  BASIC ATTACK – DOWNWARD SLASH TRAIL (frames 2-7: trail follows the white guide)',font=ImageFont.truetype(F,24),fill=(255,214,120))
for k,p in enumerate(src):
    c=Image.open(p).convert('RGBA').resize((cw,ch)); g=Image.new('RGBA',(cw,ch),(0,255,0,255)); g.alpha_composite(c)
    x,y=(k%4)*cw,top+(k//4)*ch; im.paste(g.convert('RGB'),(x,y))
    if 1<=k<=6:   # arc de la ora 11 (deasupra capului) la ora 4 (jos în față)
        cx,cy,r=x+cw*.40,y+ch*.64,ch*.42; A1=[-95,-40,0,12,25,35][k-1]; A0=max(-135,A1-[40,95,125,110,80,45][k-1]); a0,a1=math.radians(A0),math.radians(A1)
        pts=[(cx+r*math.cos(a0+(a1-a0)*t/30), cy+r*math.sin(a0+(a1-a0)*t/30)) for t in range(31)]
        d.line(pts,fill=(255,255,255),width=5)
    d.text((x+8,y+6),str(k+1),font=ImageFont.truetype(F,26),fill=(0,0,0))
im.save('art/ref/A3_slash_ref.jpg',quality=92)
