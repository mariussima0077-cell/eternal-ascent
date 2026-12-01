# Ca regrid.py, dar granițele cadrelor sunt date de mână pe fiecare rând (când un efect mare trece în celula vecină)
# python3 tools/regrid_manual.py <planșa> <ieșire> "0,384,768,1152,1536" "0,386,800,1184,1536" [PAD]
import sys, numpy as np
from PIL import Image
src,out=sys.argv[1],sys.argv[2]; rows=[list(map(int,r.split(','))) for r in sys.argv[3:5]]; PAD=int(sys.argv[5]) if len(sys.argv)>5 else 200
a=np.array(Image.open(src).convert('RGB')); H,W=a.shape[:2]; cw,ch=W//4,H//2; NW=cw+2*PAD
o=np.zeros((H,NW*4,3),np.uint8); o[...]=[0,255,0]
for r,b in enumerate(rows):
    for c in range(4):
        x0,x1=b[c],b[c+1]; d=c*NW+PAD+(x0-c*cw)
        o[r*ch:(r+1)*ch,d:d+(x1-x0)]=a[r*ch:(r+1)*ch,x0:x1]
Image.fromarray(o).save(out); print(o.shape)
