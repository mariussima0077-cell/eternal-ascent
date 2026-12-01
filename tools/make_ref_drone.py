# Referința #D1 – cele 4 forme ale dronei (vechi) + eroul/petul pentru stil
from PIL import Image, ImageDraw, ImageFont
F='/usr/share/fonts/truetype/dejavu/DejaVuSans-Bold.ttf'
W,H=1536,1124
im=Image.new('RGB',(W,H),(0,255,0)); d=ImageDraw.Draw(im)
d.rectangle([0,0,W,100],fill=(30,28,34))
d.text((24,22),'#D1  DRONE FORMS 1-4 (new style)',font=ImageFont.truetype(F,46),fill=(255,214,130))
f=ImageFont.truetype(F,26); fs=ImageFont.truetype(F,22)
def frame(i):
    s=Image.open(f'assets/drone{i}_sheet.webp').convert('RGBA'); fw=s.width//9
    c=s.crop((0,0,fw,s.height)); return c.crop(c.getbbox())
d.text((40,130),'OLD forms – redraw ALL 4, same order, each one bigger and stronger:',font=f,fill=(0,0,0))
names=['1 Arcane Sphere (Lv.1)','2 Arcane Drone (Lv.50)','3 Arcane Exemplar (Lv.100)','4 Arcane Overdrive (Lv.150)']
for i in range(4):
    c=frame(i+1); k=330/c.width*(.80+.07*i); c=c.resize((int(c.width*k),int(c.height*k)),Image.LANCZOS)
    cx=192+384*i; im.paste(c,(cx-c.width//2,360-c.height//2),c)
    tw=d.textlength(names[i],font=fs); d.text((cx-tw/2,500),names[i],font=fs,fill=(0,0,0))
d.text((40,640),'NEW: chibi, glossy painted,',font=f,fill=(0,0,0))
d.text((40,680),'same style as the hero and the pet.',font=f,fill=(0,0,0))
d.text((40,720),'All 4 face RIGHT, floating (no ground).',font=f,fill=(0,0,0))
d.text((1000,590),'HERO + PET = style',font=f,fill=(0,0,0))
h=Image.open('art/01b_hero_concept_chibi.png').convert('RGB').crop((0,0,470,1024)).resize((207,450))
im.paste(h,(1290,640)); d.rectangle([1288,638,1498,1091],outline=(255,230,120),width=3)
p=Image.open('art/pet/P1_pet_concept.png').convert('RGB').crop((0,200,512,1024))
p=p.resize((180,int(p.height*180/512))); im.paste(p,(1100,1091-p.height))
im.save('art/ref/D1_drone_forms_ref.jpg',quality=92)
