# Referințe pentru planșele de animație ale dronei: python3 tools/make_ref_drone_anim.py D5 "DRONE IDLE (hover loop)" "1-8: ..."
import sys
from PIL import Image, ImageDraw, ImageFont
F='/usr/share/fonts/truetype/dejavu/DejaVuSans-Bold.ttf'
num,title,notes=sys.argv[1],sys.argv[2],sys.argv[3:]
W,H=1536,1024+100+40*max(1,len(sys.argv)-3)
im=Image.new('RGB',(W,H),(0,255,0)); d=ImageDraw.Draw(im)
TOP=100+40*len(notes)
d.rectangle([0,0,W,TOP],fill=(30,28,34))
d.text((24,22),f'#{num}  {title}',font=ImageFont.truetype(F,44),fill=(255,214,130))
f=ImageFont.truetype(F,24)
import os; t=Image.open(os.environ.get('FORM','art/drone/form1.png'))
for i in range(8):
    x0=(i%4)*384; y0=TOP+(i//4)*512
    d.rectangle([x0+2,y0+2,x0+381,y0+509],outline=(0,120,0),width=3)
    d.text((x0+12,y0+10),str(i+1),font=ImageFont.truetype(F,34),fill=(0,90,0))
    if i==0: im.paste(t,(x0+192-t.width//2,y0+256-t.height//2),t)
for k,l in enumerate(notes): d.text((28,96+k*40),l,font=f,fill=(255,255,255))
im.save(f'art/ref/{num}_drone_ref.jpg',quality=90)
