import sys, os, pickle, numpy as np, cv2, subprocess, shutil
from PIL import Image
sys.path.insert(0,'/tmp'); sys.path.insert(0,'.')
import s60, smooth60 as S
FPS=60; W,H=1280,540; GY=470; CX=250   # character anchor x on screen
EA='/home/claude/eternal-ascent/'
# walk: per-pair tween (x3 if err<=9 else x2)
def walk_seq():
    fr=s60.load('/tmp/an/gw8'); o=list(range(1,9)); out=[]
    for i,k in enumerate(o):
        j=o[(i+1)%8]; e=S.warp_err(k,j,fr[k-1],fr[j-1]); K=3 if e<=9 else 2
        seq=[fr[k-1]]+[S.inter(k,j,fr[k-1],fr[j-1],q/K) for q in range(1,K)]
        out+= [(im,.11/len(seq),k) for im in seq]
    return out
R=pickle.load(open('/tmp/s60.pkl','rb')); R['gw8']=walk_seq()
def feather(c):
    h,w=c.shape[:2]; fx=np.clip(np.minimum(np.arange(w),np.arange(w)[::-1])/(w*.18),0,1); fy=np.clip(np.minimum(np.arange(h),np.arange(h)[::-1])/(h*.12),0,1)
    return c*(fy[:,None]*fx[None,:])[...,None]
def fxcells(p):
    im=np.array(Image.open(EA+p).convert('RGB')).astype(np.float32)/255; c=im.shape[1]//4; r=im.shape[0]//4
    m=8; cs=[im[(k//4)*r+m:(k//4+1)*r-m,(k%4)*c+m:(k%4+1)*c-m] for k in range(16)]
    return [feather(c) for c in cs]
FX={'t1':fxcells('art/fx/FXT1_cannon_shot_16.png'),'t2':fxcells('art/fx/FXT2_starfall_16.png'),'g1':fxcells('art/fx/FXG1_rune_shockwave_16.png')}
def GYc(sc,key):
    h=FX[key][0].shape[0]*sc; return int(GY-h*0.42)
def bg():
    b=np.zeros((H,W,3),np.float32); b[:]=np.array([30,25,40])/255
    b[GY:]=np.array([36,31,46])/255; b[GY:GY+3]=np.array([70,61,85])/255; return b
def put(canvas, fr, x, y):  # fr RGBA float, top-left x,y
    h,w=fr.shape[:2]; x0,y0=max(0,x),max(0,y); x1,y1=min(W,x+w),min(H,y+h)
    if x1<=x0 or y1<=y0: return
    f=fr[y0-y:y1-y, x0-x:x1-x]; a=f[...,3:]
    canvas[y0:y1,x0:x1]=canvas[y0:y1,x0:x1]*(1-a)+f[...,:3]*a
def add(canvas, cell, cx, cy, sc=1.0, fade=1.0):  # additive, centered
    c=cv2.resize(cell,None,fx=sc,fy=sc,interpolation=cv2.INTER_LINEAR)*fade; h,w=c.shape[:2]; x,y=int(cx-w/2),int(cy-h/2)
    x0,y0=max(0,x),max(0,y); x1,y1=min(W,x+w),min(H,y+h)
    if x1>x0 and y1>y0: canvas[y0:y1,x0:x1]=np.clip(canvas[y0:y1,x0:x1]+c[y0-y:y1-y,x0-x:x1-x],0,1)
def bbox(fr):
    ys,xs=np.where(fr[...,3]>.3); return xs.min(),ys.min(),xs.max(),ys.max()
class Scene:
    def __init__(s,name): s.name=name; s.frames=[]; s.fx=[]; s.t=0.0
    def play(s,key,impact=None,on_impact=None,times=1):
        for _ in range(times):
            t=0.0
            for im,d,k in R[key]:
                n=max(1,round(d*FPS))
                for _ in range(n):
                    s.frames.append(im)
                if impact and k==impact and on_impact:
                    on_impact(s, len(s.frames)-n, im); on_impact=None if times==1 else on_impact
    def render(s,out):
        tmp='/tmp/sc_'+s.name; shutil.rmtree(tmp,True); os.makedirs(tmp)
        for i,im in enumerate(s.frames):
            c=bg(); put(c, im, CX-200, GY-360)
            for f in s.fx: f(c,i)
            cv2.imwrite(f'{tmp}/{i:05d}.png', (c[...,::-1]*255).astype(np.uint8))
        subprocess.run(['ffmpeg','-loglevel','error','-y','-framerate',str(FPS),'-i',f'{tmp}/%05d.png','-c:v','libx264','-preset','veryfast','-crf','20','-pix_fmt','yuv420p',out],check=True)
# ---- effects as functions of global frame index ----
def seq_fx(cells, start, x, y, sc=1.0, step=3, path=None):
    def f(c,i):
        k=(i-start)//step
        if 0<=k<len(cells):
            px,py=(path(k/len(cells)) if path else (x,y)); add(c,cells[k],px,py,sc)
    return f
def loop_fx(cells, start, dur, path, sc=1.0, step=3):
    def f(c,i):
        if start<=i<start+dur:
            k=((i-start)//step)%len(cells); px,py=path((i-start)/dur); add(c,cells[k],px,py,sc)
    return f
# ---- GOLEM ----
g=Scene('golem')
g.play('gi',times=3); g.play('gw8',times=3); g.play('gi',times=1)
def punch(s,i0,im):
    x0,y0,x1,y1=bbox(im); fx,fy=CX-200+x1-10, GY-360+(y0+y1)//2-20
    s.fx.append(seq_fx(FX['t1'][8:13],i0,fx,fy,.7,step=3))
g.play('gp',impact=9,on_impact=punch); g.play('gi'); g.play('gp',impact=9,on_impact=punch); g.play('gi')
def slam(s,i0,im):
    x0,y0,x1,y1=bbox(im); gx=CX-200+x1-40
    s.fx.append(seq_fx(FX['g1'][0:4],i0,gx,GYc(1.5,'g1'),1.5,step=4))
    dur=45; s.fx.append(loop_fx(FX['g1'][4:12],i0+12,dur,lambda p:(gx+120+p*700,GYc(1.5,'g1')),1.5,step=4))
    s.fx.append(seq_fx(FX['g1'][12:16],i0+12+dur,gx+820,GYc(1.5,'g1'),1.5,step=4))
g.play('gs',impact=9,on_impact=slam); g.play('gi',times=2)
g.render('/tmp/Golem 60fps cu efecte.mp4')
# ---- TORTOISE ----
t=Scene('tortoise')
t.play('ti',times=3)
def shot(s,i0,im):
    x0,y0,x1,y1=bbox(im); mx,my=CX-200+x1-5, GY-360+y0+35
    s.fx.append(seq_fx(FX['t1'][0:4],i0,mx+10,my,.8,step=3))
    dur=22; tx=1120
    s.fx.append(loop_fx(FX['t1'][4:8],i0+6,dur,lambda p:(mx+40+p*(tx-mx-40),my+p*(GY-110-my)),.8,step=3))
    s.fx.append(seq_fx(FX['t1'][8:16],i0+6+dur,tx,GY-110,1.0,step=3))
t.play('tc',impact=9,on_impact=shot); t.play('ti'); t.play('tc',impact=9,on_impact=shot); t.play('ti')
base={}
def barrage(s,i0,im):
    pass
# starfall: shots at frames 7,10,13 -> schedule by scanning frames
start=len(t.frames); t.play('tsk'); t.play('ti',times=3)
# find source-frame timing for 7,10,13 in tsk sequence
idx=start; marks={}
for im,d,k in R['tsk']:
    n=max(1,round(d*FPS))
    if k in (7,10,13) and k not in marks: marks[k]=idx
    idx+=n
for n,(k,tx) in enumerate(zip((7,10,13),(900,1030,1160))):
    i0=marks[k]+18; dur=24
    t.fx.append(loop_fx(FX['t2'][0:4],i0,dur,lambda p,tx=tx:(tx-260+p*260,-60+p*(GY-80+60)),.9,step=3))
    t.fx.append(seq_fx(FX['t2'][4:16],i0+dur,tx,GYc(1.0,'t2'),1.0,step=4))
t.render('/tmp/Testoasa 60fps cu efecte.mp4')
print(len(g.frames),len(t.frames))
