# Referința #D16 – raza ARCANE OVERDRIVE: 2 coloane × 4 rânduri, celule 768×256, pe NEGRU
from PIL import Image, ImageDraw, ImageFont
F='/usr/share/fonts/truetype/dejavu/DejaVuSans-Bold.ttf'
notes=["Light effect only, on pure BLACK. The huge beam the form 4 drone fires every 12 s, hitting ALL enemies.",
"8 frames, 2 COLUMNS x 4 ROWS, each cell 768x256 (wide). The beam is HORIZONTAL in the middle of the cell,",
"from the LEFT edge (where the drone eye is, bright glowing source) to the RIGHT edge (touching it).",
"1-2: thin beam shoots out, 3-5: full thick white-blue beam with rune rings and sparks, 6-8: thins out and fades."]
TOP=100+40*len(notes); W,H=1536,TOP+1024
im=Image.new('RGB',(W,H),(0,0,0)); d=ImageDraw.Draw(im)
d.rectangle([0,0,W,TOP],fill=(30,28,34)); d.text((24,22),'#D16  ARCANE OVERDRIVE beam – 8 frames, BLACK',font=ImageFont.truetype(F,44),fill=(255,214,130))
f=ImageFont.truetype(F,24)
for k,l in enumerate(notes): d.text((28,96+k*40),l,font=f,fill=(255,255,255))
for i in range(8):
    x0=(i%2)*768; y0=TOP+(i//2)*256
    d.rectangle([x0+2,y0+2,x0+765,y0+253],outline=(60,60,60),width=3); d.text((x0+12,y0+8),str(i+1),font=ImageFont.truetype(F,30),fill=(110,110,110))
dr=Image.open('art/drone/f4_atk/3.png'); dr=dr.resize((dr.width*2//5,dr.height*2//5)); im.paste(dr,(10,TOP+128-dr.height//2-10),dr)
d.line([(170,TOP+128),(740,TOP+128)],fill=(80,170,255),width=8); d.polygon([(740,TOP+112),(764,TOP+128),(740,TOP+144)],fill=(200,240,255))
im.save('art/ref/D16_drone_ref.jpg',quality=90)
