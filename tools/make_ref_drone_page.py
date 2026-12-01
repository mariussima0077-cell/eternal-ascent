# Referința #D2 – schița paginii DRONES noi (zonele goale; textul și elementele le pune codul)
from PIL import Image, ImageDraw, ImageFont
F='/usr/share/fonts/truetype/dejavu/DejaVuSans-Bold.ttf'
W,H=1024,1536
im=Image.new('RGB',(W,H),(22,24,44)); d=ImageDraw.Draw(im)
f=ImageFont.truetype(F,26); fs=ImageFont.truetype(F,20); ft=ImageFont.truetype(F,34)
def box(x0,y0,x1,y1,t,c=(255,214,130)):
    d.rounded_rectangle([x0,y0,x1,y1],18,outline=c,width=4)
    for k,line in enumerate(t.split('\n')):
        tw=d.textlength(line,font=fs); d.text(((x0+x1)/2-tw/2,(y0+y1)/2-12*len(t.split('\n'))+k*26),line,font=fs,fill=c)
d.rectangle([0,0,W,70],fill=(10,10,16)); d.text((20,16),'#D2  DRONE PAGE – layout sketch (EMPTY plates)',font=ft,fill=(255,214,130))
box(212,95,812,175,'TITLE PLATE (empty, gear emblem)')
box(900,100,990,175,'X')
box(60,200,964,720,'',(120,200,255))
d.text((330,215),'BIG SHOWCASE: magic forge / crystal cave',font=fs,fill=(120,200,255))
d.text((380,240),'glowing round pedestal at the bottom',font=fs,fill=(120,200,255))
dr=Image.open('art/drone/form1.png'); dr=dr.resize((int(dr.width*1.25),int(dr.height*1.25))); im.paste(dr,(512-dr.width//2,470-dr.height//2),dr)
d.text((400,640),'(drone drawn by code)',font=fs,fill=(200,200,200))
box(80,420,150,500,'<'); box(874,420,944,500,'>')
box(60,740,964,900,'',(255,214,130)); d.text((270,750),'EVOLUTION ROW: 4 round slots joined by a line',font=fs,fill=(255,214,130))
for i in range(4):
    cx=170+228*i; d.ellipse([cx-62,785,cx+62,890],outline=(255,214,130),width=4)
    t=Image.open(f'art/drone/form{i+1}.png'); k=100/max(t.size); t=t.resize((int(t.width*k),int(t.height*k))); im.paste(t,(cx-t.width//2,838-t.height//2),t)
box(60,920,964,1010,'LEVEL BAR + STATS plate (empty)')
box(60,1030,500,1330,'UPGRADE panel\n(cost row)\n\n[ big gold button ] [ small MAX ]')
box(524,1030,964,1330,'SKILLS panel\n4 slots stacked\n(icon + name)')
box(60,1350,964,1440,'DRONE GEARS counter plate (empty)')
im.save('art/ref/D2_drone_page_ref.jpg',quality=90)
