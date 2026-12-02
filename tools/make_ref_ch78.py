# Referințele conceptelor cap. 7-8: monstrul vechi (pixel, din istoria git) + un monstru nou ca stil + harta
# python3 tools/make_ref_ch78.py NUM key NAME ROLE style.png STYLELBL NOTE old.webp FRAMES map.jpg MAPLBL
import sys
from PIL import Image, ImageDraw, ImageFont
num,key,name,role,style,stylelbl,note=sys.argv[1:8]
F='/usr/share/fonts/truetype/dejavu/DejaVuSans-Bold.ttf'
fb=ImageFont.truetype(F,34); fs=ImageFont.truetype(F,24)
c=Image.new('RGB',(1536,1024),(30,30,36)); d=ImageDraw.Draw(c)
d.text((30,20),f'#{num}  {name} CONCEPT - {role}',font=fb,fill=(255,214,130))
old=Image.open(f'{sys.argv[8]}').convert('RGBA'); n=int(sys.argv[9]); fw=old.width//n
g=Image.new('RGB',(400,380),(0,255,0)); fr=old.crop((0,0,fw,old.height)); fr.thumbnail((380,360),Image.NEAREST)
g.paste(fr,((400-fr.width)//2,(380-fr.height)//2),fr); c.paste(g,(30,100)); d.text((30,490),'OLD (idea only)',font=fs,fill=(255,255,255))
st=Image.open(style).convert('RGB'); st.thumbnail((630,420)); c.paste(st,(560,90)); d.text((560,95+st.height),stylelbl,font=fs,fill=(255,255,255))
m=Image.open(sys.argv[10]).convert('RGB'); m.thumbnail((270,400)); c.paste(m,(30,580)); d.text((30,590+m.height),sys.argv[11],font=fs,fill=(255,255,255))
d.text((760,630),'faces LEFT (walks toward the hero)',font=fs,fill=(130,230,130))
d.text((760,680),note,font=fs,fill=(255,170,130))
d.text((760,730),'size 1536x1024, green #00FF00 background',font=fs,fill=(130,230,130))
c.save(f'art/ref/{num}_{key}_concept_ref.jpg',quality=88); print('ok')
