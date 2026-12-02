# v0.169: referința #W1 / #W2 – cadrele de legătură la DRAGONFIRE WRATH (START și END din assets/hero_f1_ult.webp)
import sys
from PIL import Image, ImageDraw, ImageFont
F='/usr/share/fonts/truetype/dejavu/DejaVuSans-Bold.ttf'
ult=Image.open('assets/hero_f1_ult.webp').convert('RGBA')
def cell(i): c,r=i%8,i//8; return ult.crop((c*480,r*400,c*480+480,r*400+400))
def ref(out,title,a,b):
    cw,ch,pad=480,400,16; W=pad+2*(cw+pad)+90; H=70+ch+60
    im=Image.new('RGB',(W,H),(30,30,36)); d=ImageDraw.Draw(im)
    d.text((pad,18),title,font=ImageFont.truetype(F,26),fill=(255,214,120))
    for k,(i,l) in enumerate([(a,'START = frame 1'),(b,'END = frame 8')]):
        x=pad+k*(cw+pad+90); g=Image.new('RGBA',(cw,ch),(0,255,0,255)); g.alpha_composite(cell(i)); im.paste(g.convert('RGB'),(x,70))
        d.text((x+8,70+ch+12),l,font=ImageFont.truetype(F,24),fill=(240,240,240))
    d.text((pad+cw+pad+10,70+ch//2-20),'→ 6',font=ImageFont.truetype(F,30),fill=(255,214,120))
    im.save(out,quality=92)
ref('art/ref/W1_ult_bridge1_ref.jpg','#W1  DRAGONFIRE WRATH BRIDGE 1 – 8 frames from START to END',8,9)
ref('art/ref/W2_ult_bridge2_ref.jpg','#W2  DRAGONFIRE WRATH BRIDGE 2 – 8 frames from START to END',17,18)
