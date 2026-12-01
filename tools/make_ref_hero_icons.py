# Referința #H2 – iconițele paginii eroului (3×2 pe verde, fără ramă): PETS, DRONES, BAG, XP, GOLD, PROMOTION
from PIL import Image, ImageDraw, ImageFont
F='/usr/share/fonts/truetype/dejavu/DejaVuSans-Bold.ttf'
W,H=1536,1024; C=512
im=Image.new('RGB',(W,H),(0,255,0)); d=ImageDraw.Draw(im)
f=ImageFont.truetype(F,30); fs=ImageFont.truetype(F,22)
N=[('1 PETS','pet head (Moonlight Pup)','art/pet/f1_idle/0.png'),('2 DRONES','our drone (form 1)','art/drone/form1.png'),('3 BAG','leather backpack',None),
   ('4 XP','purple crystal + glowing tome',None),('5 GOLD','pile of gold coins',None),('6 PROMOTION','gold-blue crest with star',None)]
for k,(t,sub,ref) in enumerate(N):
    x,y=(k%3)*C,(k//3)*C
    d.rectangle([x+2,y+2,x+C-3,y+C-3],outline=(0,90,0),width=4)
    d.text((x+20,y+14),t,font=f,fill=(0,60,0)); d.text((x+20,y+52),sub,font=fs,fill=(0,60,0))
    if ref:
        r=Image.open(ref).convert('RGBA'); r=r.crop(r.getbbox()); s=300/max(r.size); r=r.resize((int(r.width*s),int(r.height*s)))
        im.paste(r,(x+C//2-r.width//2,y+C//2-r.height//2+30),r)
    else:
        d.ellipse([x+156,y+186,x+356,y+386],outline=(0,90,0),width=4); d.text((x+200,y+270),'icon here',font=fs,fill=(0,60,0))
d.text((20,H-40),'#H2 HERO PAGE ICONS – 3x2, 512 px each, green #00FF00, NO frame, NO text',font=fs,fill=(0,60,0))
im.save('art/ref/H2_hero_icons_ref.jpg',quality=90)
