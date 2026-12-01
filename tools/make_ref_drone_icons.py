# Referința #D4 – iconițele celor 4 skilluri ale dronei (2×2 pe 1024×1024)
from PIL import Image, ImageDraw, ImageFont
F='/usr/share/fonts/truetype/dejavu/DejaVuSans-Bold.ttf'
W,H=1024,1124
im=Image.new('RGB',(W,H),(0,255,0)); d=ImageDraw.Draw(im)
d.rectangle([0,0,W,100],fill=(30,28,34))
d.text((24,26),'#D4  DRONE SKILL ICONS (2x2)',font=ImageFont.truetype(F,40),fill=(255,214,130))
f=ImageFont.truetype(F,28); fs=ImageFont.truetype(F,21)
info=[('1 ARCANE BOLT','blue magic bolt shot','from the drone eye',1),('2 CHAIN SPARK','lightning jumping','between 3 targets',2),
      ('3 FOCUS LENS','crystal lens + crosshair','(critical hits)',3),('4 ARCANE OVERDRIVE','huge beam from the eye','hitting everything',4)]
for i,(n,a,b,fm) in enumerate(info):
    x0=(i%2)*512; y0=100+(i//2)*512; cx,cy=x0+256,y0+256
    d.ellipse([cx-210,cy-210,cx+210,cy+210],outline=(212,160,40),width=10)
    t=Image.open(f'art/drone/form{fm}.png'); k=150/max(t.size); t=t.resize((int(t.width*k),int(t.height*k)),Image.LANCZOS)
    im.paste(t,(cx-t.width//2,cy-110-t.height//2),t)
    for k2,l in enumerate([n,a,b]):
        tw=d.textlength(l,font=f if k2==0 else fs); d.text((cx-tw/2,cy-10+k2*36),l,font=f if k2==0 else fs,fill=(0,0,0))
im.save('art/ref/D4_drone_icons_ref.jpg',quality=90)
