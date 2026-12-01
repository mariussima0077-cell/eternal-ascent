# Taie o planșă de dronă 4×2 (celule 384×512, verde) în cadre, păstrează plutirea (poziția în celulă),
# și face planșa de joc: un rând de 8 cadre, aceeași cutie pentru toate.  python3 tools/cut_drone_idle.py art/drone/D5_drone_idle.png art/drone/f1_idle assets/drone_f1_idle.webp
import sys, os, numpy as np
from PIL import Image
src,outdir,sheet=sys.argv[1:4]
im=np.array(Image.open(src).convert('RGB')).astype(np.int16); H,W=im.shape[:2]
r,g,b=im[...,0],im[...,1],im[...,2]; green=g-np.maximum(r,b)
a=np.clip(255-(green-40)*4,0,255).astype(np.uint8); im[...,1]=np.where(green>0,np.maximum(r,b),g)
rgba=Image.fromarray(np.dstack([np.clip(im,0,255).astype(np.uint8),a]))
cw,ch=W//4,H//2; cells=[rgba.crop(((i%4)*cw,(i//4)*ch,(i%4+1)*cw,(i//4+1)*ch)) for i in range(8)]
# rândul de jos poate sta mai jos/sus decât cel de sus: aliniem rândul 2 pe media rândului 1
def cy(c): bb=c.getbbox(); return (bb[1]+bb[3])/2
d=sum(cy(c) for c in cells[:4])/4-sum(cy(c) for c in cells[4:])/4
for i in range(4,8):
    n=Image.new('RGBA',cells[i].size); n.paste(cells[i],(0,int(round(d)))); cells[i]=n
bbs=[c.getbbox() for c in cells]; box=(min(x[0] for x in bbs)-4,min(x[1] for x in bbs)-4,max(x[2] for x in bbs)+4,max(x[3] for x in bbs)+4)
os.makedirs(outdir,exist_ok=True); fr=[c.crop(box) for c in cells]
for i,f in enumerate(fr): f.save(f'{outdir}/{i}.png')
fw,fh=fr[0].size; sh=Image.new('RGBA',(fw*8,fh))
for i,f in enumerate(fr): sh.paste(f,(i*fw,0))
sh.save(sheet,quality=90,method=6); print('cadru',fw,fh,'aliniere rând 2',round(d,1))
fr[0].save(f'{outdir}_preview.gif',save_all=True,append_images=fr[1:],duration=110,loop=0,disposal=2)
