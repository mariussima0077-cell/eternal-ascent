# Fulgerul CHAIN SPARK (#D9, 4×2 pe NEGRU, orizontal de la o margine la alta) → planșă transparentă pe un rând.
# Fără estompare la stânga/dreapta (capetele ating marginile), doar sus/jos.  python3 tools/fx_chain.py art/drone/D9_drone_chain.png assets/fx_dchain.webp
import sys, numpy as np
from PIL import Image
src,dst=sys.argv[1:3]; HB,K=300,.5
a=np.array(Image.open(src).convert('RGB')).astype(np.float32)/255; H,W=a.shape[:2]; cw,ch=W//4,H//2
al=np.clip((a.max(axis=2)-.04)/.96,0,1); rgb=np.where(al[...,None]>0,a/np.maximum(a.max(axis=2,keepdims=True),1e-4),0); full=np.dstack([rgb,al])
fr=[]
for i in range(8):
    c=full[(i//4)*ch:(i//4+1)*ch,(i%4)*cw:(i%4+1)*cw]; y0=ch//2-HB//2; c=c[y0:y0+HB].copy()
    yy=np.arange(HB)[:,None]; c[...,3]*=np.clip(np.minimum(yy,HB-1-yy)/30,0,1)
    fr.append(Image.fromarray((c*255).clip(0,255).astype(np.uint8)).resize((round(cw*K),round(HB*K)),Image.LANCZOS))
fw,fh=fr[0].size; sh=Image.new('RGBA',(fw*8,fh))
for i,f in enumerate(fr): sh.paste(f,(i*fw,0))
sh.save(dst,quality=88,method=6); print(dst,sh.size)
