#!/usr/bin/env python3
"""Claritate monștri 60 fps (7 dec 2026): cât de moi sunt cadrele (Laplacian) per animație + mărirea pe telefon. node tools/dump_enemy.js index.html /tmp/enemy.json; python3 tools/mon_clarity.py"""
import json,sys,numpy as np,cv2
from PIL import Image
import os; R=os.path.dirname(os.path.abspath(__file__))+'/../'
M=json.load(open(R+'art/mon60.json')); E=json.load(open('/tmp/enemy.json'))
CELLH=187; DPR=3
def sharp(a):
    al=a[...,3].astype(np.float32)/255
    if al.sum()<200: return None
    g=cv2.cvtColor(a[...,:3],cv2.COLOR_RGB2GRAY).astype(np.float32)*al+128*(1-al)
    m=cv2.erode((al>.5).astype(np.uint8),np.ones((5,5)))>0
    L=cv2.Laplacian(g,cv2.CV_32F)
    return float(np.abs(L[m]).mean()) if m.sum()>100 else None
out=[]
for k,m in M.items():
    im=np.array(Image.open(R+m['sheet']).convert('RGBA')); g=m['grid']; c,r=g['cols'],g['rows']
    cw,ch=im.shape[1]//c,im.shape[0]//r
    h=E.get(k,{}).get('h',1)
    disp=CELLH*h*g['box']['h']*DPR  # device px of the cell height on screen
    mag=disp/ch
    # sharpness per anim: source vs tween frames, estimated by sharpness dips
    rep={}
    for an,A in m['anim'].items():
        fr=A['f']; s=[]
        for i in dict.fromkeys(fr):
            x,y=(i%c)*cw,(i//c)*ch; v=sharp(im[y:y+ch,x:x+cw]); 
            if v: s.append(v)
        if len(s)>2: rep[an]=(round(min(s)/np.median(s),2),round(np.median(s),1))
    worst=min((v[0],a) for a,v in rep.items()) if rep else None
    out.append((k,round(mag,2),cw,ch,worst,rep))
for o in sorted(out,key=lambda o:-o[1]): print(o[0],'mag',o[1],'cell',o[2],o[3],'worst',o[4])
json.dump(out,open('/tmp/an/clar.json','w'))
