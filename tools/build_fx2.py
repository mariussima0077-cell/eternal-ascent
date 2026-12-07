"""Efectele noi #FXH1 heal, #FXS1 rune shield, #FXB1 Berserk, #FXI1 Indomitable Shield (7 dec 2026, Marius: „pasivele să fie mai vii”).
Planșa 4×4 pe negru → 32 de cadre (între două cadre: amestec 50 %, cu bucla închisă unde e cazul) → foaie 8×4 de 256 px (assets/fx2_<nume>.webp).
Negrul devine transparent (alfa). Măsoară și linia de sol (ring) a fiecărei foi.   python3 tools/build_fx2.py"""
import os, json, numpy as np
from PIL import Image
R=os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
FX={'heal':('FXH1_heal_16.png',None),'rshield':('FXS1_runeshield_16.png',(5,11)),'berserk':('FXB1_berserk_16.png',(0,15)),'indom':('FXI1_indomitable_16.png',(8,13))}
out={}
for k,(f,loop) in FX.items():
    im=Image.open(f'{R}/art/fx2/{f}').convert('RGB').resize((1024,1024),Image.LANCZOS); a=np.array(im).astype(np.float32)
    cells=[a[(i//4)*256:(i//4+1)*256,(i%4)*256:(i%4+1)*256] for i in range(16)]
    cells=[np.where(c.max(2,keepdims=True)<10,0,c) for c in cells]   # negru curat
    fr=[]
    for i in range(16):
        fr.append(cells[i]); j=i+1
        if loop and i==loop[1]: j=loop[0]
        if j<16: fr.append((cells[i]+cells[j])/2)
        else: fr.append(cells[i])
    sh=np.zeros((1024,2048,3),np.float32)
    for n,c in enumerate(fr): sh[(n//8)*256:(n//8+1)*256,(n%8)*256:(n%8+1)*256]=c
    # negru → transparent (alfa = luminozitatea maximă, culoarea „ne-premultiplicată”) ca să meargă și fără mix-blend-mode (ex. în interiorul eroului)
    al=sh.max(2,keepdims=True)/255; rgb=np.where(al>0,sh/np.maximum(al,1e-3),0).clip(0,255)
    rgba=np.concatenate([rgb,(al*255).clip(0,255)],2).astype(np.uint8)
    Image.fromarray(rgba,'RGBA').save(f'{R}/assets/fx2_{k}.webp','WEBP',quality=85,method=6)
    # linia de sol: cel mai de jos rând luminos (mediană pe cadre)
    ys=[]
    for c in cells:
        m=c.max(2)>60; r=np.where(m.any(1))[0]
        if len(r): ys.append(r.max()/256)
    out[k]={'gy':round(float(np.median(ys)),3),'loop':[loop[0]*2,loop[1]*2+1] if loop else None}
    print(k,out[k],os.path.getsize(f'{R}/assets/fx2_{k}.webp')//1024,'KB')
json.dump(out,open(f'{R}/art/fx2/fx2.json','w'))
