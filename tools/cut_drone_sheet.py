# Planșele dronei (4×2, celule 384×512, verde) → o singură planșă de joc pe un rând, aceeași cutie pentru toate cadrele.
# python3 tools/cut_drone_sheet.py assets/drone_f1.webp art/drone/f1 idle=art/drone/D5_drone_idle.png atk=art/drone/D6_drone_attack.png
# Plutirea / reculul din planșe se păstrează (poziția în celulă); rândul 2 se aliniază pe rândul 1 al aceleiași planșe.
import sys, os, numpy as np
from PIL import Image
out,outdir=sys.argv[1:3]; parts=[a.split('=',1) for a in sys.argv[3:]]
def key(src):
    im=np.array(Image.open(src).convert('RGB')).astype(np.int16)
    r,g,b=im[...,0],im[...,1],im[...,2]; green=g-np.maximum(r,b)
    a=np.clip(255-(green-40)*4,0,255).astype(np.uint8); im[...,1]=np.where(green>0,np.maximum(r,b),g)
    return Image.fromarray(np.dstack([np.clip(im,0,255).astype(np.uint8),a]))
def cells(src):
    rgba=key(src); W,H=rgba.size; cw,ch=W//4,H//2
    cs=[rgba.crop(((i%4)*cw,(i//4)*ch,(i%4+1)*cw,(i//4+1)*ch)) for i in range(8)]
    cy=lambda c:(lambda bb:(bb[1]+bb[3])/2)(c.getbbox())
    d=sum(cy(c) for c in cs[:4])/4-sum(cy(c) for c in cs[4:])/4
    for i in range(4,8):
        n=Image.new('RGBA',cs[i].size); n.paste(cs[i],(0,int(round(d)))); cs[i]=n
    return cs
allc=[];names=[]
for n,src in parts:
    cs=cells(src); allc+=cs; names+=[n]*8
bbs=[c.getbbox() for c in allc]; box=(max(0,min(x[0] for x in bbs)-4),max(0,min(x[1] for x in bbs)-4),max(x[2] for x in bbs)+4,max(x[3] for x in bbs)+4)
fr=[c.crop(box) for c in allc]; fw,fh=fr[0].size
for k,(n,_) in enumerate(parts):
    os.makedirs(f'{outdir}_{n}',exist_ok=True)
    for i in range(8): fr[k*8+i].save(f'{outdir}_{n}/{i}.png')
    fr[k*8].save(f'{outdir}_{n}_preview.gif',save_all=True,append_images=fr[k*8+1:k*8+8],duration=110,loop=0,disposal=2)
sh=Image.new('RGBA',(fw*len(fr),fh))
for i,f in enumerate(fr): sh.paste(f,(i*fw,0))
sh.save(out,quality=90,method=6); print('cadre',len(fr),'cutie',fw,fh,'box',box)
