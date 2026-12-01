# Referința #AFK1 – fundalul paginii AFK REWARDS pe tot ecranul (Marius, 1 dec: „remake pagină” → „promt”).
# ChatGPT dă 1024x1536 → pagina = ecran de telefon înalt 708x1536 în mijloc, marginile negre (se taie).
# Harta + eroul, textele, numerele, iconițele și itemele le pune codul (v0.161 `.afk2`).
from PIL import Image, ImageDraw, ImageFont
F='/usr/share/fonts/truetype/dejavu/DejaVuSans-Bold.ttf'
W,H,PW=1024,1536,708; X0=(W-PW)//2; X1=X0+PW
im=Image.new('RGB',(W,H),(0,0,0)); d=ImageDraw.Draw(im); d.rectangle([X0,0,X1,H],fill=(16,22,36))
fs=ImageFont.truetype(F,17); ft=ImageFont.truetype(F,22); fb=ImageFont.truetype(F,26)
GOLD,BLUE,SIL,RED,PUR,CY=(255,214,130),(130,190,255),(210,220,240),(255,90,90),(200,140,255),(110,210,255)
def box(x0,y0,x1,y1,t,c=GOLD,r=16):
    x0+=X0; x1+=X0; d.rounded_rectangle([x0,y0,x1,y1],r,outline=c,width=4); L=t.split('\n')
    for k,line in enumerate(L):
        tw=d.textlength(line,font=fs); d.text(((x0+x1)/2-tw/2,(y0+y1)/2-11*len(L)+k*22),line,font=fs,fill=c)
for x in (8,X1+8):
    for k,line in enumerate(['BLACK','EMPTY','SIDE','(cut)']): d.text((x+30,700+k*34),line,font=fb,fill=RED)
d.text((X0+14,14),'#AFK1 AFK REWARDS PAGE - full phone screen',font=ft,fill=GOLD)
d.text((X0+14,42),'tall page 708x1536 in the middle, ALL plates EMPTY',font=fs,fill=SIL)
box(90,80,618,170,'TITLE PLATE (hourglass + crossed swords emblem)')
box(24,200,684,620,'SCENE WINDOW - ornate gold frame\ninside = plain flat dark (map + hero added by code)\n\n(small empty stage tag plate top-left inside)',GOLD,20)
box(24,650,684,730,'TIME BAR plate: long empty bar slot\n(small hourglass ornament on the left)',SIL)
box(24,760,344,1010,'GOLD reward panel\ngold trim, warm glow\n(empty)',GOLD)
box(364,760,684,1010,'XP reward panel\npurple trim, violet glow\n(empty)',PUR)
box(24,1040,684,1090,'LOOT header ribbon (empty)',SIL,12)
box(24,1110,684,1370,'LOOT panel - dark inset tray\n(items added by code)',SIL)
box(24,1400,344,1500,'gold button\n(EQUIP BEST)',GOLD)
box(364,1400,684,1500,'blue glowing button\n(CLAIM)',CY)
im.save('art/ref/AFK1_afk_page_ref.jpg',quality=90); print('ok')
