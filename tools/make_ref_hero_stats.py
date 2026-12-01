# Referința #H3 – iconițele statisticilor (3×2 pe verde, fără ramă): HP, ATK, DEF, CRIT, DOUBLE, TRIPLE
from PIL import Image, ImageDraw, ImageFont
F='/usr/share/fonts/truetype/dejavu/DejaVuSans-Bold.ttf'
W,H=1536,1024; C=512
im=Image.new('RGB',(W,H),(0,255,0)); d=ImageDraw.Draw(im)
f=ImageFont.truetype(F,30); fs=ImageFont.truetype(F,22)
N=[('1 HP','red heart crystal'),('2 ATK','sword'),('3 DEF','shield'),('4 CRIT','red target / burst'),('5 DOUBLE','2 crossed swords + 2 slash marks'),('6 TRIPLE','3 swords fanned + 3 slash marks')]
for k,(t,sub) in enumerate(N):
    x,y=(k%3)*C,(k//3)*C
    d.rectangle([x+2,y+2,x+C-3,y+C-3],outline=(0,90,0),width=4)
    d.text((x+20,y+14),t,font=f,fill=(0,60,0)); d.text((x+20,y+52),sub,font=fs,fill=(0,60,0))
    d.ellipse([x+136,y+156,x+376,y+396],outline=(0,90,0),width=4); d.text((x+206,y+265),'icon here',font=fs,fill=(0,60,0))
d.text((20,H-40),'#H3 HERO STAT ICONS – 3x2, 512 px each, green #00FF00, NO frame, NO text',font=fs,fill=(0,60,0))
im.save('art/ref/H3_hero_stats_ref.jpg',quality=90)
