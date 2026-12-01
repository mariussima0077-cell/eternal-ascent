# Referința unei animații: conceptul + chenar auriu pe poza de folosit
# python3 tools/make_ref_pose.py 69 wolf "FROST WOLF WALK" art/68_wolf_concept.png x0 y0 x1 y1 "use the MIDDLE pose (running)"
import sys
from PIL import Image, ImageDraw, ImageFont
num,key,name,src,x0,y0,x1,y1,note=sys.argv[1:10]
F='/usr/share/fonts/truetype/dejavu/DejaVuSans-Bold.ttf'; fb=ImageFont.truetype(F,34); fs=ImageFont.truetype(F,26)
im=Image.open(src).convert('RGB')
c=Image.new('RGB',(im.width,im.height+110),(28,26,34)); c.paste(im,(0,60)); d=ImageDraw.Draw(c)
d.text((20,12),f'#{num}  {name}',font=fb,fill=(255,214,130))
d.rectangle([int(x0),int(y0)+60,int(x1),int(y1)+60],outline=(255,214,130),width=6)
d.text((20,im.height+72),note+'  ·  faces LEFT  ·  1536x1024, 4x2 frames, green #00FF00',font=fs,fill=(130,230,130))
c.save(f'art/ref/{num}_{key}_ref.jpg',quality=88); print(num,'ok')
