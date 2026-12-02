# Referințele #UI1 (ramă 9-slice pentru ferestrele din cod) și #UI2 (plăcile de buton) – v0.198
from PIL import Image, ImageDraw, ImageFont
import os
R=os.path.join(os.path.dirname(os.path.abspath(__file__)),'..')
F=lambda n: ImageFont.truetype('/usr/share/fonts/truetype/dejavu/DejaVuSans-Bold.ttf',n)
im=Image.new('RGB',(1024,1024),(0,255,0)); d=ImageDraw.Draw(im)
d.rectangle([40,40,984,984],fill=(40,20,60),outline=(230,180,60),width=8); d.rectangle([140,140,884,884],outline=(255,255,255),width=3)
for x,y in [(40,40),(984,40),(40,984),(984,984)]: d.ellipse([x-30,y-30,x+30,y+30],fill=(220,0,0))
d.text((512,470),'#UI1 PANEL FRAME',fill=(255,255,255),font=F(48),anchor='mm'); d.text((512,540),'inside = plain dark, NO ornaments',fill=(255,255,255),font=F(30),anchor='mm')
d.text((512,600),'ornaments ONLY in the 4 corners (red)',fill=(255,255,255),font=F(30),anchor='mm'); d.text((512,660),'edges between corners = plain straight gold',fill=(255,255,255),font=F(30),anchor='mm')
im.save(os.path.join(R,'art','ref','UI1_panel_frame_ref.jpg'),quality=90)
im=Image.new('RGB',(1536,1024),(0,255,0)); d=ImageDraw.Draw(im)
for i,(n,c) in enumerate([('1 GOLD button',(230,170,40)),('2 DARK button',(60,30,90)),('3 RED button',(150,20,20))]):
    y=120+i*300; d.rounded_rectangle([118,y,1418,y+220],radius=60,fill=c,outline=(255,255,255),width=4); d.text((768,y+110),n+'  (empty, no text)',fill=(255,255,255),font=F(44),anchor='mm')
d.text((20,20),'#UI2 BUTTON PLATES 1536x1024 – 3 wide empty buttons, ornaments only at the two ENDS',fill=(0,0,0),font=F(30))
im.save(os.path.join(R,'art','ref','UI2_buttons_ref.jpg'),quality=90)
print('ok')
