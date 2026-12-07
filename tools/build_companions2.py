"""Rune Golem (în locul tancului) + Crystal Tortoise (în locul dronei) – foile de luptă „60 fps” (Marius, 6 dec 2026).
- planșele din art/sheets/ (GA*, TA*) → tools/sheet_anim.py (tăiere + aliniere) → ACEEAȘI MĂRIME în toate animațiile
  (Marius: „să fie aceeași mărime între cadre”: mersul #GA2b era desenat ~35 % mai mare) + același punct pe orizontală
- cadre intermediare cu tools/smooth60 (regulile din CLAUDE.md: bucle ×2 dacă warp_err ≤ 12, atacuri ×2 doar la pregătire / revenire, lovitura curată)
- ieșire: assets/golem_l1.webp, assets/tort_f1.webp + art/comp2.json (cadre, durate, impact)
python3 tools/build_companions2.py   (folosește tools/smooth60_c2.py = copia lui smooth60.py de pe preview-hero-b1)"""
import os, sys, json, glob, subprocess, numpy as np
from PIL import Image
sys.path.insert(0,os.path.dirname(os.path.abspath(__file__))); import smooth60_c2 as S
R=os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
def run_sa(sheet,name,cols=4,rows=4,anchor='foot'):
    out=f'/tmp/c2/{name}'; subprocess.run(['python3',f'{R}/tools/sheet_anim.py',f'{R}/art/sheets/{sheet}','--name',name,'--out',out,'--cols',str(cols),'--rows',str(rows),'--anchor',anchor,'--loops','1'],check=True,capture_output=True)
    return [np.array(Image.open(f).convert('RGBA')).astype(np.float32)/255 for f in sorted(glob.glob(out+'/f/*.png'))]
def box(a):
    ys,xs=np.where(a[...,3]>.3); return xs.min(),ys.min(),xs.max(),ys.max()
def norm(frames, ref_h, ref_cx, use='f1'):
    hs=[box(f)[3]-box(f)[1] for f in frames]; h=hs[0] if use=='f1' else float(np.median(hs)); k=ref_h/h
    b=box(frames[0]); cx=(b[0]+b[2])/2
    out=[]
    H,W=frames[0].shape[:2]
    for f in frames:
        im=Image.fromarray((f*255).astype(np.uint8),'RGBA'); im=im.resize((round(W*k),round(H*k)),Image.LANCZOS)
        cv=Image.new('RGBA',(W,H),(0,0,0,0)); base=360   # sol la y=360, x ancorat pe centrul cadrului 1
        cv.alpha_composite(im,(round(ref_cx-cx*k),round(base-base*k)))
        out.append(np.array(cv).astype(np.float32)/255)
    return out,k
def seq(fr,name,durs,loop,impact=0,K=2):
    S._F.clear(); n=len(fr); res=[]
    pairs=[(i,(i+1)%n if loop else i+1) for i in range(n)]
    ok_loop=loop and all(S.warp_err(i,j,fr[i],fr[j])<=12 for i,j in pairs)
    for i,j in pairs:
        d=durs[i]
        if loop: kk=K if ok_loop else 1
        else:
            strike = impact and impact-4 <= i <= impact-1     # 0-based: cadrele dinaintea impactului + impactul
            kk=1 if (j>=n or strike or S.warp_err(i,j,fr[i],fr[j])>8) else K
        if kk>1 and j<n:
            for q in range(kk): res.append((fr[i] if q==0 else S.inter(i,j,fr[i],fr[j],q/kk), d/kk, i))
        else: res.append((fr[i],d,i))
    return res, ok_loop
def atk_durs(n,impact):   # ca în sheet_anim: pregătire lentă, lovitură rapidă, hit-stop pe impact
    return [.08 if k<impact-2 else .04 if k<impact else .14 if k==impact else .065 for k in range(1,n+1)]
def pack(name, anims, scale, out_png):
    # union bbox → tăiere, apoi grilă
    allf=[f for a in anims.values() for f,_,_ in a['seq']]
    bx=[box(f) for f in allf]; x0=min(b[0] for b in bx)-4; y0=min(b[1] for b in bx)-4; x1=max(b[2] for b in bx)+4; y1=max(b[3] for b in bx)+4
    cw,ch=round((x1-x0)*scale),round((y1-y0)*scale); cols=max(1,4000//cw); n=len(allf); rows=-(-n//cols)
    assert rows*ch<=4096, (rows,ch)
    sheet=Image.new('RGBA',(cols*cw,rows*ch),(0,0,0,0)); meta={'cw':cw,'ch':ch,'cols':cols,'rows':rows,'anims':{}}
    k=0
    for an,a in anims.items():
        idx=[];dur=[];src=[]
        for f,d,i in a['seq']:
            im=Image.fromarray((f*255).astype(np.uint8),'RGBA').crop((x0,y0,x1,y1)).resize((cw,ch),Image.LANCZOS)
            sheet.paste(im,((k%cols)*cw,(k//cols)*ch)); idx.append(k); dur.append(round(d,4)); src.append(i+1); k+=1
        meta['anims'][an]={'f':idx,'d':dur,'src':src,**{kk:v for kk,v in a.items() if kk not in('seq',)}}
    ib=box(anims['idle']['seq'][0][0])
    meta['foot']=round((360-y0)/(y1-y0),4); meta['cx']=round(((ib[0]+ib[2])/2-x0)/(x1-x0),4); meta['bodyH']=round((ib[3]-ib[1])/(y1-y0),4)
    meta['bodyTop']=round((ib[1]-y0)/(y1-y0),4); meta['right']=round((ib[2]-x0)/(x1-x0),4)
    sheet.save(out_png,'WEBP',quality=86,method=6); print(name,sheet.size,n,'frames', os.path.getsize(out_png)//1024,'KB')
    return meta
def main():
    os.makedirs('/tmp/c2',exist_ok=True); M={}
    # ---------- GOLEM ----------
    gi=run_sa('GA1b_golem_l1_idle_side_16.png','gi'); b=box(gi[0]); ref_h=b[3]-b[1]; ref_cx=(b[0]+b[2])/2
    gi,_=norm(gi,ref_h,ref_cx)
    gw,kw=norm(run_sa('GA2c_golem_l1_walk_8_gemini.png','gw',4,2,'head')[:7],ref_h,ref_cx,'median'); print('walk scale',round(kw,3))   # v0.285: mersul de la Gemini (cadrul 8 ≈ 7, scos)
    gp,_=norm(run_sa('GA4b_golem_l1_punch_side_16.png','gp'),ref_h,ref_cx)
    gs,_=norm(run_sa('GA3b_golem_l1_slam_side_16.png','gs'),ref_h,ref_cx)
    gk,_=norm(run_sa('GA5_golem_l1_hit_ko_side_16.png','gk'),ref_h,ref_cx)
    A={}
    A['idle']={'seq':seq(gi,'gi',[.07]*16,True)[0]}
    A['walk']={'seq':seq(gw,'gw',[.125]*7,True)[0]}
    A['atk']={'seq':seq(gp,'gp',atk_durs(16,9),False,9)[0],'hit':9}
    A['skill']={'seq':seq(gs,'gs',atk_durs(16,9),False,9)[0],'hit':9}
    A['hurt']={'seq':[(gk[i],.06,i) for i in range(4)]}
    A['ko']={'seq':[(gk[i],.085,i) for i in range(4,16)]}
    M['golem']=pack('golem',A,.62,f'{R}/assets/golem_l1.webp')
    # ---------- TORTOISE ----------
    ti=run_sa('TA1_tortoise_f1_idle_16.png','ti'); b=box(ti[0]); th=b[3]-b[1]; tcx=(b[0]+b[2])/2
    ti,_=norm(ti,th,tcx); tc,_=norm(run_sa('TA3_tortoise_f1_cannon_16.png','tc'),th,tcx); tk,_=norm(run_sa('TA4_tortoise_f1_starfall_16.png','tk'),th,tcx)
    B={}
    B['idle']={'seq':seq(ti,'ti',[.075]*16,True)[0]}
    B['atk']={'seq':seq(tc,'tc',atk_durs(16,9),False,9)[0],'hit':9}
    kd=[.08]*16; kd[6]=kd[9]=kd[12]=.1
    B['skill']={'seq':seq(tk,'tk',kd,False,13)[0],'shots':[7,10,13]}
    M['tort']=pack('tort',B,.55,f'{R}/assets/tort_f1.webp')
    json.dump(M,open(f'{R}/art/comp2.json','w'))
    print(json.dumps({k:{a:len(v['f']) for a,v in m['anims'].items()}|{'foot':m['foot'],'cx':m['cx'],'bodyH':m['bodyH']} for k,m in M.items()}))

if __name__=='__main__': main()
