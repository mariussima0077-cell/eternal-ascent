# Referința #UI5 (plăcuțe mici: rând, cutie, bară, soclu rotund, tab) – v0.199
from PIL import Image, ImageDraw, ImageFont
import os
R=os.path.join(os.path.dirname(os.path.abspath(__file__)),'..')
F=lambda n: ImageFont.truetype('/usr/share/fonts/truetype/dejavu/DejaVuSans-Bold.ttf',n)
im=Image.new('RGB',(1536,1024),(0,255,0)); d=ImageDraw.Draw(im)
d.text((20,14),'#UI5 SMALL UI PLATES 1536x1024 – all empty, no text',fill=(0,0,0),font=F(30))
d.rounded_rectangle([100,80,1436,230],radius=30,fill=(40,20,60),outline=(230,180,60),width=6); d.text((768,155),'1 ROW PLATE (dark, thin gold edge, ends ornament only)',fill=(255,255,255),font=F(32),anchor='mm')
d.rounded_rectangle([100,300,1436,380],radius=40,fill=(10,5,20),outline=(230,180,60),width=6); d.text((768,340),'2 PROGRESS BAR FRAME (empty dark inside)',fill=(255,255,255),font=F(28),anchor='mm')
d.rounded_rectangle([100,440,1436,500],radius=30,fill=(240,190,60)); d.text((768,470),'3 BAR FILL (gold glow)',fill=(0,0,0),font=F(28),anchor='mm')
d.rounded_rectangle([100,580,420,900],radius=30,fill=(40,20,60),outline=(230,180,60),width=6); d.text((260,740),'4 BOX',fill=(255,255,255),font=F(36),anchor='mm')
d.ellipse([520,600,800,880],fill=(30,20,40),outline=(230,180,60),width=10); d.text((660,740),'5 SOCKET',fill=(255,255,255),font=F(30),anchor='mm')
d.rounded_rectangle([900,600,1400,720],radius=24,fill=(60,30,90),outline=(230,180,60),width=5); d.text((1150,660),'6 TAB dark',fill=(255,255,255),font=F(30),anchor='mm')
d.rounded_rectangle([900,780,1400,900],radius=24,fill=(230,170,40),outline=(255,255,255),width=5); d.text((1150,840),'7 TAB gold',fill=(0,0,0),font=F(30),anchor='mm')
im.save(os.path.join(R,'art','ref','UI5_plates_ref.jpg'),quality=90); print('ok')
# #UI6 – butonul rotund CLOSE + inelul rotund pentru butoanele-iconiță
im=Image.new('RGB',(1536,1024),(0,255,0)); d=ImageDraw.Draw(im)
d.text((20,14),'#UI6 ROUND BUTTONS 1536x1024',fill=(0,0,0),font=F(30))
d.ellipse([180,250,680,750],fill=(180,20,20),outline=(230,180,60),width=24); d.text((430,500),'1 CLOSE (X)',fill=(255,255,255),font=F(40),anchor='mm')
d.ellipse([856,250,1356,750],fill=(0,255,0),outline=(230,180,60),width=60); d.text((1106,500),'2 RING (hollow, green inside)',fill=(0,0,0),font=F(28),anchor='mm')
im.save(os.path.join(R,'art','ref','UI6_round_ref.jpg'),quality=90); print('ok6')
# #UI7 – iconițe mici (lacăt, bifă, fulger, insigna EQUIPPED)
im=Image.new('RGB',(1536,1024),(0,255,0)); d=ImageDraw.Draw(im)
d.text((20,14),'#UI7 SMALL ICONS 1536x1024 – 4 icons, each ~300x300',fill=(0,0,0),font=F(30))
for i,(n,c) in enumerate([('1 PADLOCK',(200,160,60)),('2 CHECK',(40,180,60)),('3 LIGHTNING',(255,200,40)),('4 EQUIPPED BADGE',(230,170,40))]):
    x=100+i*350; d.rounded_rectangle([x,360,x+300,660],radius=40,fill=c,outline=(255,255,255),width=4); d.text((x+150,700),n,fill=(0,0,0),font=F(30),anchor='mm')
im.save(os.path.join(R,'art','ref','UI7_icons_ref.jpg'),quality=90); print('ok7')
