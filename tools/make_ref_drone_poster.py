# Referința #D3 – posterul NEW DRONE: posterul vechi (așezarea) + cele 4 forme noi
from PIL import Image, ImageDraw, ImageFont
F='/usr/share/fonts/truetype/dejavu/DejaVuSans-Bold.ttf'
W,H=1536,1124
im=Image.new('RGB',(W,H),(0,255,0)); d=ImageDraw.Draw(im)
d.rectangle([0,0,W,100],fill=(30,28,34))
d.text((24,22),'#D3  NEW DRONE POSTER (new drones, same layout)',font=ImageFont.truetype(F,44),fill=(255,214,130))
f=ImageFont.truetype(F,26); fs=ImageFont.truetype(F,22)
old=Image.open('assets/ui/drone_poster.webp').convert('RGB').resize((768,512))
d.text((40,120),'OLD poster = layout (WRONG levels 30/60/100)',font=f,fill=(0,0,0))
im.paste(old,(40,160)); d.rectangle([38,158,810,674],outline=(200,0,0),width=4)
d.text((850,120),'NEW drones (use these):',font=f,fill=(0,0,0))
pos=[(850,170),(1180,170),(850,420),(1180,420)]
for i in range(4):
    t=Image.open(f'art/drone/form{i+1}.png'); k=min(300/t.width,220/t.height); t=t.resize((int(t.width*k),int(t.height*k)),Image.LANCZOS)
    x,y=pos[i]; im.paste(t,(x+150-t.width//2,y+110-t.height//2),t)
    d.text((x+20,y+222),['1 Lv.1','2 Lv.50','3 Lv.100','4 Lv.150'][i],font=fs,fill=(0,0,0))
lines=['Big drone on top-left = NEW form 1 (Arcane Sphere).','Upgrade Path = the 4 NEW forms with:',
 '   Lv.1 Arcane Sphere (1 star)   |   Lv.50 Arcane Drone (3 stars)',
 '   Lv.100 Arcane Exemplar (5 stars)   |   Lv.150 Arcane Overdrive (6 stars)',
 'Same night crystal style, same texts: Drone / Arcane Sphere / Assist Drone / Upgrade Path.']
for k,l in enumerate(lines): d.text((40,720+k*44),l,font=f,fill=(0,0,0))
im.save('art/ref/D3_drone_poster_ref.jpg',quality=90)
