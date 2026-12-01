# Referințele conceptelor cap. 6 (The Frozen Throne): monstrul vechi (pixel, din istoria git) + monstrul nou al cap. 4 ca stil + harta
# Folosire: python3 tools/make_ref_ch6.py 68 wolf "FROST WOLF" "chapter 6 normal monster" art/54_scorp_concept.png "NEW chapter 4 monster = the style" "white-blue fur + ice, NO green"
import sys
from PIL import Image, ImageDraw, ImageFont
num,key,name,role,style,stylelbl,note=sys.argv[1:8]
F='/usr/share/fonts/truetype/dejavu/DejaVuSans-Bold.ttf'
fb=ImageFont.truetype(F,34); fs=ImageFont.truetype(F,24)
c=Image.new('RGB',(1536,1024),(30,30,36)); d=ImageDraw.Draw(c)
d.text((30,20),f'#{num}  {name} CONCEPT - {role}',font=fb,fill=(255,214,130))
old=Image.open(f'art/ch6/old_{key}.webp').convert('RGBA'); n=12; fw=old.width//n
g=Image.new('RGB',(400,380),(0,255,0)); fr=old.crop((0,0,fw,old.height)); fr.thumbnail((380,360),Image.NEAREST)
g.paste(fr,((400-fr.width)//2,(380-fr.height)//2),fr); c.paste(g,(30,100)); d.text((30,490),'OLD (idea only)',font=fs,fill=(255,255,255))
st=Image.open(style).convert('RGB'); st.thumbnail((630,420)); c.paste(st,(560,90)); d.text((560,95+st.height),stylelbl,font=fs,fill=(255,255,255))
m=Image.open('assets/map5.jpg').convert('RGB'); m.thumbnail((270,400)); c.paste(m,(30,580)); d.text((30,590+m.height),'chapter 6 map: The Frozen Throne',font=fs,fill=(255,255,255))
d.text((760,630),'faces LEFT (walks toward the hero)',font=fs,fill=(130,230,130))
d.text((760,680),note,font=fs,fill=(255,170,130))
d.text((760,730),'size 1536x1024, green #00FF00 background',font=fs,fill=(130,230,130))
c.save(f'art/ref/{num}_{key}_concept_ref.jpg',quality=88); print('ok')
