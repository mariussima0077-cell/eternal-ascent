# #UI5 → assets/ui/ui199/: row, bar, fill, box, socket, tab_dark, tab_gold (v0.199)
import os
import numpy as np
from PIL import Image
from scipy import ndimage
R=os.path.join(os.path.dirname(os.path.abspath(__file__)),'..'); A=lambda *p: os.path.join(R,*p)
OUT=A('assets','ui','ui199'); os.makedirs(OUT,exist_ok=True)
def key(a):
    a=a.astype(np.float32); r,g,b=a[...,0],a[...,1],a[...,2]; m=np.maximum(r,b); k=g-m
    lab,_=ndimage.label(k>40); edge=set(np.unique(np.concatenate([lab[0],lab[-1],lab[:,0],lab[:,-1]])))-{0}
    bg=ndimage.binary_dilation(np.isin(lab,list(edge)),iterations=2)&(k>10)
    al=np.where(bg,np.clip((90-k)/60,0,1),1.0); g2=np.where(bg&(k>0),np.minimum(g,m+8),g)
    return np.dstack([r,g2,b,al*255]).clip(0,255).astype(np.uint8)
b=key(np.array(Image.open(A('art','ui199','UI5_plates.png')).convert('RGB')))
lab,n=ndimage.label(b[...,3]>40); sl=ndimage.find_objects(lab)
objs=[(int((lab==i+1).sum()),s) for i,s in enumerate(sl)]; objs=[o for o in objs if o[0]>8000]
objs.sort(key=lambda o:(o[1][0].start//150,o[1][1].start))
names=['row','bar','fill','box','socket','tab_dark','tab_gold']
# ordine: rândurile de sus (row, bar, fill), apoi box, socket, tab_dark; tab_gold e sub tab_dark
top=sorted([o for o in objs if o[1][0].start<520],key=lambda o:o[1][0].start)
bot=sorted([o for o in objs if o[1][0].start>=520],key=lambda o:(o[1][1].start,o[1][0].start))
W={'row':640,'bar':640,'fill':640,'box':240,'socket':160,'tab_dark':300,'tab_gold':300}
def isring(o):
    c=b[o[1]]; return (c[...,3]>40).mean()<.8   # cercul umple mai puțin din dreptunghi decât pătratul
sq=[o for o in bot if o[1][0].stop-o[1][0].start>250]; ring=[o for o in sq if isring(o)]; box=[o for o in sq if not isring(o)]
tabs=sorted([o for o in bot if o not in sq],key=lambda o:o[1][0].start)
for nm,(s,sl_) in zip(names,top+box+ring+tabs):
    c=b[sl_]; w=W[nm]; Image.fromarray(c).resize((w,max(8,round(w*c.shape[0]/c.shape[1]))),Image.LANCZOS).save(os.path.join(OUT,nm+'.webp'),quality=90,method=6); print(nm,c.shape)
# #UI6 → close.webp (butonul ✕) + ring.webp (inelul butoanelor-iconiță; interiorul verde → transparent)
b=key(np.array(Image.open(A('art','ui199','UI6_round.png')).convert('RGB')))
a=np.array(Image.open(A('art','ui199','UI6_round.png')).convert('RGB')).astype(np.int16); k=a[...,1]-np.maximum(a[...,0],a[...,2])
b[...,3]=np.where(k>60,0,b[...,3])   # și găurile verzi închise (interiorul inelului)
lab,n=ndimage.label(b[...,3]>40); objs=sorted([(int((lab==i+1).sum()),s) for i,s in enumerate(ndimage.find_objects(lab))],key=lambda o:-o[0])[:2]
objs.sort(key=lambda o:o[1][1].start)
for nm,(s,sl_) in zip(['close','ring'],objs):
    c=b[sl_]; Image.fromarray(c).resize((160,round(160*c.shape[0]/c.shape[1])),Image.LANCZOS).save(os.path.join(OUT,nm+'.webp'),quality=90,method=6); print(nm,c.shape)
# #UI7 → lock / check / bolt / eqb (iconițe mici). Bifa verde: cheia doar din margini (flood-fill), interiorul rămâne
b=key(np.array(Image.open(A('art','ui199','UI7_icons.png')).convert('RGB')))
lab,n=ndimage.label(b[...,3]>40); objs=sorted([(int((lab==i+1).sum()),s) for i,s in enumerate(ndimage.find_objects(lab))],key=lambda o:-o[0])[:4]
objs.sort(key=lambda o:o[1][1].start)
for nm,(s,sl_) in zip(['lock','check','bolt','eqb'],objs):
    c=b[sl_]; m=max(c.shape[:2]); sq=np.zeros((m,m,4),np.uint8); y=(m-c.shape[0])//2; x=(m-c.shape[1])//2; sq[y:y+c.shape[0],x:x+c.shape[1]]=c
    Image.fromarray(sq).resize((96,96),Image.LANCZOS).save(os.path.join(OUT,nm+'.webp'),quality=90,method=6); print(nm,c.shape)
