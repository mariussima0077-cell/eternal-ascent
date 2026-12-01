# Referință pentru un efect pe NEGRU (4×2 celule 384×512): python3 tools/make_ref_fx_black.py D8 "titlu" poza_mica.png "nota 1" "nota 2"...
import sys
from PIL import Image, ImageDraw, ImageFont
F='/usr/share/fonts/truetype/dejavu/DejaVuSans-Bold.ttf'
num,title,pic,notes=sys.argv[1],sys.argv[2],sys.argv[3],sys.argv[4:]
TOP=100+40*len(notes); W,H=1536,TOP+1024
im=Image.new('RGB',(W,H),(0,0,0)); d=ImageDraw.Draw(im)
d.rectangle([0,0,W,TOP],fill=(30,28,34)); d.text((24,22),f'#{num}  {title}',font=ImageFont.truetype(F,44),fill=(255,214,130))
f=ImageFont.truetype(F,24)
for k,l in enumerate(notes): d.text((28,96+k*40),l,font=f,fill=(255,255,255))
for i in range(8):
    x0=(i%4)*384; y0=TOP+(i//4)*512
    d.rectangle([x0+2,y0+2,x0+381,y0+509],outline=(60,60,60),width=3); d.text((x0+12,y0+10),str(i+1),font=ImageFont.truetype(F,34),fill=(110,110,110))
p=Image.open(pic).convert('RGBA'); k=min(330/p.width,300/p.height); p=p.resize((int(p.width*k),int(p.height*k)))
im.paste(p,(192-p.width//2,TOP+256-p.height//2),p)
im.save(f'art/ref/{num}_drone_ref.jpg',quality=90)
