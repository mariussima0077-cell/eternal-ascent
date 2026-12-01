# Proiectilul dronei (#D7, 4×2 pe NEGRU) → planșă transparentă pe un rând, miezul alb aliniat în același punct.
# python3 tools/fx_bolt.py art/drone/D7_drone_bolt.png assets/fx_dbolt.webp
import sys, numpy as np
from PIL import Image
src,dst=sys.argv[1:3]; BW,BH,CX,CY,K=440,220,350,110,.5     # cutia, miezul la (CX,CY), micșorare
a=np.array(Image.open(src).convert('RGB')).astype(np.float32)/255; H,W=a.shape[:2]; cw,ch=W//4,H//2
al=np.clip((a.max(axis=2)-.04)/.96,0,1); rgb=np.where(al[...,None]>0,a/np.maximum(a.max(axis=2,keepdims=True),1e-4),0)
full=np.dstack([rgb,al]); frames=[]
for i in range(8):
    c=full[(i//4)*ch:(i//4+1)*ch,(i%4)*cw:(i%4+1)*cw]; lum=a[(i//4)*ch:(i//4+1)*ch,(i%4)*cw:(i%4+1)*cw].min(axis=2)
    ys,xs=np.where(lum>lum.max()*.92); cx,cy=int(xs.mean()),int(ys.mean())     # miezul = zona cea mai albă
    out=np.zeros((BH,BW,4),np.float32)
    x0,y0=cx-CX,cy-CY
    sx0,sy0=max(0,x0),max(0,y0); sx1,sy1=min(cw,x0+BW),min(ch,y0+BH)
    out[sy0-y0:sy1-y0,sx0-x0:sx1-x0]=c[sy0:sy1,sx0:sx1]
    yy,xx=np.mgrid[0:BH,0:BW]; fade=np.clip(np.minimum(np.minimum(yy,BH-1-yy),np.minimum(xx,BW-1-xx))/18,0,1); out[...,3]*=fade
    frames.append(Image.fromarray((out*255).clip(0,255).astype(np.uint8)).resize((round(BW*K),round(BH*K)),Image.LANCZOS)); print(i,cx,cy)
fw,fh=frames[0].size; sh=Image.new('RGBA',(fw*8,fh))
for i,f in enumerate(frames): sh.paste(f,(i*fw,0))
sh.save(dst,quality=88,method=6); print(dst,sh.size,'miez',CX*K,CY*K)
