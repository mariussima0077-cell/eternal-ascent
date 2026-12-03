# Referințele cap. 9 (Crypt of the Dead): concept nou fără monstru vechi = stilul cap. 8 + harta
# python3 tools/make_ref_ch9.py NUM key NAME ROLE style.png STYLELBL NOTE map.jpg MAPLBL
import sys
from PIL import Image, ImageDraw, ImageFont
num,key,name,role,style,stylelbl,note,mp,mplbl=sys.argv[1:10]
F='/usr/share/fonts/truetype/dejavu/DejaVuSans-Bold.ttf'
fb=ImageFont.truetype(F,34); fs=ImageFont.truetype(F,24)
c=Image.new('RGB',(1536,1024),(30,30,36)); d=ImageDraw.Draw(c)
d.text((30,20),f'#{num}  {name} CONCEPT - {role}',font=fb,fill=(255,214,130))
st=Image.open(style).convert('RGB'); st.thumbnail((960,640)); c.paste(st,(30,90)); d.text((30,96+st.height),stylelbl,font=fs,fill=(255,255,255))
m=Image.open(mp).convert('RGB'); m.thumbnail((360,560)); c.paste(m,(1140,90)); d.text((1140,96+m.height),mplbl,font=fs,fill=(255,255,255))
d.text((30,800),'faces LEFT (walks toward the hero)',font=fs,fill=(130,230,130))
d.text((30,850),note,font=fs,fill=(255,170,130))
d.text((30,900),'size 1536x1024, green #00FF00 background',font=fs,fill=(130,230,130))
c.save(f'art/ref/{num}_{key}_concept_ref.jpg',quality=88); print('ok')
