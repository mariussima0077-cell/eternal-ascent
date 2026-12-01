# Taie poza #D1 (4 forme ale dronei pe verde) în 4 PNG transparente: art/drone/form1..4.png
import numpy as np, sys
from PIL import Image
src=sys.argv[1] if len(sys.argv)>1 else 'art/drone/D1_drone_forms.png'
im=np.array(Image.open(src).convert('RGB')).astype(np.int16)
r,g,b=im[...,0],im[...,1],im[...,2]; green=g-np.maximum(r,b)
a=np.clip(255-(green-40)*4,0,255).astype(np.uint8)
im[...,1]=np.where(green>0,np.maximum(r,b),g)
rgba=np.dstack([np.clip(im,0,255).astype(np.uint8),a])
col=(a>40).sum(0)>2
cnt=(a>40).sum(0)
cuts=[0]
for lo,hi in [(290,340),(630,690),(1000,1060)]:   # golurile dintre forme (cea mai goală coloană)
    cuts.append(lo+int(np.argmin(cnt[lo:hi])))
cuts.append(W:=len(cnt)); print('tăieturi:',cuts)
m=list(zip(cuts[:-1],cuts[1:]))
for i,(s,e) in enumerate(m):
    sl=rgba[:,s:e].copy()
    from scipy import ndimage
    lab,n=ndimage.label(sl[...,3]>20); sz=ndimage.sum(np.ones_like(lab),lab,range(1,n+1))
    for k in range(1,n+1):   # bucăți mici rupte de la forma vecină (ating marginea tăieturii)
        ys,xs=np.where(lab==k)
        if sz[k-1]<4000 and (xs.min()==0 or xs.max()==sl.shape[1]-1 or sz[k-1]<60): sl[lab==k,3]=0
    part=Image.fromarray(sl); bb=part.getbbox(); part=part.crop(bb)
    part.save(f'art/drone/form{i+1}.png'); print(i+1,part.size)
