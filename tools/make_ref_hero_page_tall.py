# Referințele #H5a / #H5b – pagina HERO pe tot ecranul, din 2 poze lipite (1 dec 2026, Marius: „paginile pe tot ecranul”)
# #H5a = partea de SUS, 1024x1536 (portret).  #H5b = partea de JOS, 1536x1024 (landscape) – în joc micșorată la 1024x683.
# Lipite: 1024 x 2219 = exact raportul unui telefon 360x780 (9:19.5). Plăci GOALE: textul, eroul, iconițele le pune codul.
import sys
from PIL import Image, ImageDraw, ImageFont
F='/usr/share/fonts/truetype/dejavu/DejaVuSans-Bold.ttf'
G=(255,214,130); B=(120,200,255); R=(255,120,120)

def mk(W,H):
    im=Image.new('RGB',(W,H),(22,20,34)); return im,ImageDraw.Draw(im)

def box(d,x0,y0,x1,y1,t='',c=G,r=18,fs=None):
    d.rounded_rectangle([x0,y0,x1,y1],r,outline=c,width=4)
    L=t.split('\n')
    for k,line in enumerate(L):
        tw=d.textlength(line,font=fs); d.text(((x0+x1)/2-tw/2,(y0+y1)/2-13*len(L)+k*26),line,font=fs,fill=c)

def top():
    W,H=1024,1536; im,d=mk(W,H); fs=ImageFont.truetype(F,20); ft=ImageFont.truetype(F,30)
    d.rectangle([0,0,W,86],fill=(10,10,16)); d.text((20,10),'#H5a  HERO PAGE – TOP PART (1024x1536)',font=ft,fill=G)
    d.text((20,48),'top strip: only dark stone + ornaments (phone status bar)',font=fs,fill=(170,170,170))
    box(d,150,104,874,226,'TITLE PLATE (empty): name + level + stars',fs=fs)
    d.text((40,120),'dragon',font=fs,fill=G); d.text((40,146),'crest',font=fs,fill=G)
    box(d,900,120,990,210,'X',fs=fs)
    box(d,262,244,762,314,'POWER plate (empty)',fs=fs)
    for i,n in enumerate(['XP','GOLD','PROMOTION']):
        box(d,60+i*308,334,348+i*308,414,f'{n} counter\n(empty, icon by code)',fs=fs)
    box(d,214,440,810,1240,'',B)
    d.text((300,456),'BIG SHOWCASE (taller than before):',font=fs,fill=B)
    d.text((300,482),'dark-fantasy throne hall, glowing round',font=fs,fill=B)
    d.text((300,508),'gold-red pedestal at the bottom',font=fs,fill=B)
    try:
        h=Image.open('art/hero/f1_idle/0.png'); bb=h.getbbox(); h=h.crop(bb); k=560/h.height; h=h.resize((int(h.width*k),560))
        im.paste(h,(512-h.width//2,1160-h.height),h)
    except Exception: pass
    d.ellipse([300,1120,724,1210],outline=B,width=4); d.text((392,1212),'(hero drawn by code)',font=fs,fill=(200,200,200))
    for i in range(4):
        y=452+i*198
        box(d,34,y,190,y+170,'GEAR\nslot',fs=fs); box(d,834,y,990,y+170,'GEAR\nslot',fs=fs)
    box(d,50,1268,974,1488,'STATS plate (empty), bigger:\n2 columns x 3 rows\nHP · ATK · DEF · CRIT · DOUBLE · TRIPLE',fs=fs)
    d.rectangle([0,1506,W,1536],outline=R,width=4); d.text((180,1478+30),'',font=fs,fill=R)
    d.text((150,1512-0),'BOTTOM EDGE: thin straight gold divider bar, full width',font=fs,fill=R)
    return im

def bottom():
    W,H=1536,1024; im,d=mk(W,H); fs=ImageFont.truetype(F,24); ft=ImageFont.truetype(F,34)
    d.rectangle([0,0,W,30],outline=R,width=4); d.text((330,4),'TOP EDGE: same thin straight gold divider bar, full width',font=fs,fill=R)
    d.text((30,40),'#H5b  HERO PAGE – BOTTOM PART (1536x1024)',font=ft,fill=G)
    d.text((440,96),'SKILLS row: 4 big round slots joined by a gold line',font=fs,fill=G)
    for i in range(4):
        cx=330+292*i; d.ellipse([cx-115,136,cx+115,366],outline=G,width=5)
    for i,n in enumerate(['PETS','DRONES','BAG']):
        box(d,90+i*460,410,526+i*460,540,f'{n} button (empty)',fs=fs)
    box(d,70,580,1040,780,'LEVEL UP panel: cost row on the left\n+ big gold button',fs=fs)
    box(d,1070,610,1466,750,'small MAX button',fs=fs)
    d.text((420,860),'bottom strip: dark stone + ornaments only (phone navigation bar)',font=fs,fill=(170,170,170))
    return im

if __name__=='__main__':
    which=sys.argv[1] if len(sys.argv)>1 else 'both'
    if which in ('a','both'): top().save('art/ref/H5a_hero_page_top_ref.jpg',quality=90)
    if which in ('b','both'): bottom().save('art/ref/H5b_hero_page_bottom_ref.jpg',quality=90)
