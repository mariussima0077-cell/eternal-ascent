# Referința #H1 – schița paginii HERO noi (remake total, plăci GOALE; textul, eroul, iconițele le pune codul)
from PIL import Image, ImageDraw, ImageFont
F='/usr/share/fonts/truetype/dejavu/DejaVuSans-Bold.ttf'
W,H=1024,1536
im=Image.new('RGB',(W,H),(22,20,34)); d=ImageDraw.Draw(im)
fs=ImageFont.truetype(F,20); ft=ImageFont.truetype(F,32)
G=(255,214,130); B=(120,200,255)
def box(x0,y0,x1,y1,t='',c=G,r=18):
    d.rounded_rectangle([x0,y0,x1,y1],r,outline=c,width=4)
    L=t.split('\n')
    for k,line in enumerate(L):
        tw=d.textlength(line,font=fs); d.text(((x0+x1)/2-tw/2,(y0+y1)/2-13*len(L)+k*26),line,font=fs,fill=c)
d.rectangle([0,0,W,64],fill=(10,10,16)); d.text((20,14),'#H1  HERO PAGE – layout sketch (EMPTY plates)',font=ft,fill=G)
box(150,84,874,190,'TITLE PLATE (empty): hero name + level + stars')
box(900,96,990,176,'X')
box(262,204,762,264,'POWER plate (empty)')
for i,n in enumerate(['XP','GOLD','PROMOTION']):
    box(60+i*308,282,348+i*308,362,f'{n} counter\n(empty, icon by code)')
box(210,380,814,960,'',B)
d.text((330,392),'SHOWCASE: dark-fantasy throne hall',font=fs,fill=B)
d.text((350,418),'glowing round pedestal at the bottom',font=fs,fill=B)
h=Image.open('art/hero/f1_idle/0.png'); bb=h.getbbox(); h=h.crop(bb); k=470/h.height; h=h.resize((int(h.width*k),470))
im.paste(h,(512-h.width//2,900-h.height),h); d.text((420,930),'(hero drawn by code)',font=fs,fill=(200,200,200))
for i in range(4):
    y=392+i*142
    box(40,y,186,y+128,'GEAR\nslot'); box(838,y,984,y+128,'GEAR\nslot')
box(60,980,964,1130,'STATS plate (empty): 2 columns x 3 rows\nHP · ATK · DEF · CRIT · DOUBLE · TRIPLE')
d.text((300,1146),'SKILLS row: 4 round slots joined by a line',font=fs,fill=G)
for i in range(4):
    cx=200+208*i; d.ellipse([cx-52,1172,cx+52,1276],outline=G,width=4)
for i,n in enumerate(['PETS','DRONES','BAG']):
    box(100+i*288,1292,348+i*288,1380,f'{n} button\n(empty)')
box(60,1398,700,1512,'LEVEL UP panel: cost row + big gold button')
box(720,1410,964,1500,'small MAX button')
im.save('art/ref/H1_hero_page_ref.jpg',quality=90)
