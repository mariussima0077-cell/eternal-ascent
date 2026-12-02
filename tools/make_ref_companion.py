# Pozele de referință pentru prompturile #CG1-#CG3 (Companion Gear) – v0.194
from PIL import Image, ImageDraw, ImageFont
import os
R=os.path.join(os.path.dirname(os.path.abspath(__file__)),'..')
def font(n):
    for f in ['/usr/share/fonts/truetype/dejavu/DejaVuSans-Bold.ttf']:
        try: return ImageFont.truetype(f,n)
        except: pass
    return ImageFont.load_default()
def sheet(name,title,cols,rows,labels,box):
    W,H=1536,1024; cw,ch=W//cols,H//rows
    im=Image.new('RGB',(W,H),(0,255,0)); d=ImageDraw.Draw(im)
    for i,l in enumerate(labels):
        c,r=i%cols,i//cols; x,y=c*cw,r*ch
        d.rectangle([x,y,x+cw-1,y+ch-1],outline=(0,120,0),width=3)
        bx=(cw-box)//2; by=(ch-box)//2-10
        d.rectangle([x+bx,y+by,x+bx+box,y+by+box],outline=(255,255,255),width=4)
        d.text((x+cw//2,y+by+box//2),f'{i+1}',fill=(255,255,255),font=font(90),anchor='mm')
        d.text((x+cw//2,y+ch-34),l,fill=(0,0,0),font=font(28),anchor='mm')
    d.text((10,8),title,fill=(0,0,0),font=font(26))
    im.save(os.path.join(R,'art','ref',name),quality=90)
sheet('CG1_slot_icons_ref.jpg','#CG1 COMPANION GEAR SLOT ICONS  1536x1024',3,2,['1 COLLAR (pet)','2 CLAWS (pet)','3 TALISMAN (pet)','4 CORE (drone)','5 CANNON (drone)','6 CHIP (drone)'],380)
sheet('CG2_soul_orbs_ref.jpg','#CG2 SOUL ORBS  1536x1024',4,2,['1 ATK red','2 HP green','3 DEF bronze','4 CRIT RATE yellow','5 CRIT DMG pink','6 PET DMG sky blue','7 DRONE DMG violet','8 SPEED cyan'],300)
sheet('CG3_feature_icons_ref.jpg','#CG3 FEATURE ICONS  1536x1024',3,2,['1 GEAR button','2 FORGE DUST','3 FORGE','4 SYNTHESIS','5 AUTO MERGE','6 BOND'],380)
# stilul: iconițele existente
st=Image.new('RGB',(1024,300),(20,12,30))
for i,f in enumerate(['assets/ui/pet/psk_claw.webp','assets/ui/drone/dsk_bolt.webp','assets/ui/it_weapon.webp','assets/ui/ic_pet.webp','assets/ui/ic_gear.webp']):
    a=Image.open(os.path.join(R,f)).convert('RGBA').resize((180,180)); st.paste(a,(20+i*200,60),a)
ImageDraw.Draw(st).text((20,15),'STYLE REFERENCE – existing Eternal Ascent icons',fill=(255,220,120),font=font(24))
st.save(os.path.join(R,'art','ref','CG_style_ref.jpg'),quality=90)
print('ok')
# v0.196: #CG4 (pagina COMPANION GEAR) și #CG5 (DUNGEONS cu 4 taburi) = editarea pozelor existente, puse pe 1024x1536 cu benzi negre
def pad(src,dst):
    a=Image.open(os.path.join(R,src)).convert('RGB'); o=Image.new('RGB',(1024,1536),(0,0,0)); o.paste(a,((1024-a.width)//2,0)); o.save(os.path.join(R,'art','ref',dst),quality=92)
pad('assets/ui/bag_bg.webp','CG4_bag_bg_padded.jpg')
pad('assets/ui/dg_bg3.webp','CG5_dg_bg3_padded.jpg')
# v0.197: #SP5 iconițele dragonului, ale lui Lumi și BLADE DASH
if os.environ.get('SP5'): sheet('SP5_icons_ref.jpg','#SP5 DRAGON + LUMI + BLADE ICONS  1536x1024',3,2,['1 DRAGON EMBER','2 BLADE DASH skill','3 STAR ORB skill','4 LUMI portrait','5 DRAGON emblem','6 SUPPORT badge'],380)
