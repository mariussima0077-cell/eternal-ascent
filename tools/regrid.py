# re-grid a 4x2 ChatGPT sheet where frames spill into neighbour cells: assign green-keyed components to the cell
# that holds their centroid (big ones) / nearest big component, then re-lay into wider cells (pad px each side).
import sys, numpy as np
from PIL import Image
from scipy import ndimage
src,out=sys.argv[1],sys.argv[2]; PAD=int(sys.argv[3]) if len(sys.argv)>3 else 200
a=np.array(Image.open(src).convert('RGB')); H,W=a.shape[:2]; cw,ch=W//4,H//2
ai=a.astype(int); fg=(ai[...,1]-np.maximum(ai[...,0],ai[...,2]))<=60
lab,k=ndimage.label(ndimage.binary_dilation(fg,iterations=2)); lab=lab*fg
objs=ndimage.find_objects(lab); com=ndimage.center_of_mass(fg,lab,range(1,k+1)); sz=ndimage.sum(fg,lab,range(1,k+1))
NW=cw+2*PAD; o=np.zeros((H,NW*4,3),np.uint8); o[...]=[0,255,0]
cell=np.zeros(k+1,int)
for j in range(1,k+1):
    cy,cx=com[j-1]
    if sz[j-1]>3000:   # big piece: use the x of its feet (lowest 15 %), not the centroid (fists / blasts reach into the next cell)
        sl=objs[j-1]; ys,xs=np.where(lab[sl]==j); lo=ys>=ys.max()-(ys.max()-ys.min())*.15
        cx=np.median(xs[lo])+sl[1].start
    cell[j]=int(min(cy//ch,1)*4+min(cx//cw,3))
for c in range(8):
    r,col=c//4,c%4
    m=np.isin(lab,np.where(cell==c)[0][np.where(cell==c)[0]>0]) & (np.arange(H)[:,None]//ch==r)
    ys,xs=np.where(m)
    if not len(ys): continue
    dx=col*NW+PAD-col*cw
    xs2=xs+dx; ok=(xs2>=col*NW)&(xs2<(col+1)*NW)
    o[ys[ok],xs2[ok]]=a[ys[ok],xs[ok]]
Image.fromarray(o).save(out); print(o.shape)
