# Raza OVERDRIVE (#D16, 2 coloane × 4 rânduri, celule 768×256, NEGRU) → planșă transparentă pe un rând (8 cadre).
# Fără estompare stânga/dreapta (sursa e la marginea stângă, raza atinge dreapta), doar sus/jos.  python3 tools/fx_beam.py art/drone/D16_drone_beam.png assets/fx_dbeam.webp
import sys, numpy as np
from PIL import Image
src,dst=sys.argv[1:3]; K=.5
a=np.array(Image.open(src).convert('RGB')).astype(np.float32)/255; H,W=a.shape[:2]; cw,ch=W//2,H//4
al=np.clip((a.max(axis=2)-.04)/.96,0,1); rgb=np.where(al[...,None]>0,a/np.maximum(a.max(axis=2,keepdims=True),1e-4),0); full=np.dstack([rgb,al])
fr=[]
for i in range(8):
    c=full[(i//2)*ch:(i//2+1)*ch,(i%2)*cw:(i%2+1)*cw].copy(); yy=np.arange(ch)[:,None]; c[...,3]*=np.clip(np.minimum(yy,ch-1-yy)/20,0,1)
    fr.append(Image.fromarray((c*255).clip(0,255).astype(np.uint8)).resize((round(cw*K),round(ch*K)),Image.LANCZOS))
fw,fh=fr[0].size; sh=Image.new('RGBA',(fw*8,fh))
for i,f in enumerate(fr): sh.paste(f,(i*fw,0))
sh.save(dst,quality=88,method=6); print(dst,sh.size)
