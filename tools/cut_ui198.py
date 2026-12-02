# #UI1-#UI4 → assets/ui/ui198/: rama 9-slice, cele 3 butoane, vitrinele dragonului și a lui Lumi
import os
import numpy as np
from PIL import Image
from scipy import ndimage
R=os.path.join(os.path.dirname(os.path.abspath(__file__)),'..'); A=lambda *p: os.path.join(R,*p)
OUT=A('assets','ui','ui198'); os.makedirs(OUT,exist_ok=True)
def key(a):
    a=a.astype(np.float32); r,g,b=a[...,0],a[...,1],a[...,2]; m=np.maximum(r,b); k=g-m
    lab,_=ndimage.label(k>40); edge=set(np.unique(np.concatenate([lab[0],lab[-1],lab[:,0],lab[:,-1]])))-{0}
    bg=ndimage.binary_dilation(np.isin(lab,list(edge)),iterations=2)&(k>10)
    al=np.where(bg,np.clip((90-k)/60,0,1),1.0); g2=np.where(bg&(k>0),np.minimum(g,m+8),g)
    return np.dstack([r,g2,b,al*255]).clip(0,255).astype(np.uint8)
def crop(x):
    ys,xs=np.where(x[...,3]>40); return x[ys.min():ys.max()+1,xs.min():xs.max()+1]
f=crop(key(np.array(Image.open(A('art','ui198','UI1_panel_frame.png')).convert('RGB'))))
Image.fromarray(f).resize((600,600),Image.LANCZOS).save(os.path.join(OUT,'ui_frame.webp'),quality=90,method=6)
b=key(np.array(Image.open(A('art','ui198','UI2_buttons.png')).convert('RGB')))
lab,n=ndimage.label(b[...,3]>40); objs=sorted([(s,sl) for s,sl in [((lab==i).sum(),ndimage.find_objects(lab)[i-1]) for i in range(1,n+1)] if s>20000],key=lambda x:x[1][0].start)
for nm,(s,sl) in zip(['gold','dark','red'],objs[:3]):
    c=b[sl]; Image.fromarray(c).resize((640,round(640*c.shape[0]/c.shape[1])),Image.LANCZOS).save(os.path.join(OUT,f'btn_{nm}.webp'),quality=90,method=6); print(nm,c.shape)
for src,nm in [('UI3_dragon_lair.png','show_dragon.jpg'),('UI4_lumi_sky.png','show_lumi.jpg')]:
    Image.open(A('art','ui198',src)).convert('RGB').resize((640,640),Image.LANCZOS).save(os.path.join(OUT,nm),quality=85,optimize=True)
print('ok')
