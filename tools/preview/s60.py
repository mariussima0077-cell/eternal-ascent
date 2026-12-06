import sys, os, glob, numpy as np, cv2
from PIL import Image
sys.path.insert(0,'/tmp'); import smooth60 as S
def load(d): return [np.array(Image.open(f).convert('RGBA')).astype(np.float32)/255 for f in sorted(glob.glob(d+'/f/*.png'))]
def durs(n, impact):
    d={k:.07 for k in range(1,n+1)}
    if impact:
        for k in range(1,n+1):
            d[k]=.08 if k<impact-2 else .04 if k<impact else .14 if k==impact else .065
    return d
def build(name, impact=0, order=None, fps=60):
    fr=load('/tmp/an/'+name); n=len(fr); order=order or list(range(1,n+1)); d=durs(n,impact)
    S._F.clear(); out=[]  # list of (img, seconds)
    loop = not impact
    pairs=list(zip(order, order[1:]+([order[0]] if loop else [])))
    errs={(i,j):S.warp_err(i,j,fr[i-1],fr[j-1]) for i,j in pairs}
    ok_loop = loop and all(e<=12 for e in errs.values())
    log=[]
    for idx,k in enumerate(order):
        nxt = pairs[idx][1] if idx < len(pairs) else None
        if loop: K = 3 if ok_loop else 1
        else:
            strike = impact-3 <= k < impact   # frames leading into the hit stay clean
            K = 1 if (nxt is None or strike or k==impact or errs.get((k,nxt),99)>8) else 2
        if K>1:
            mids=[S.inter(k,nxt,fr[k-1],fr[nxt-1],q/K) for q in range(1,K)]
            seq=[fr[k-1]]+mids
        else: seq=[fr[k-1]]
        for im in seq: out.append((im, d[k]/len(seq), k))
    if impact: out.append((fr[0], .5, 1))
    log.append(f'{name}: loop_ok={ok_loop} max_err={max(errs.values()):.1f} -> {len(out)} cadre')
    return out, log
if __name__=='__main__':
    import pickle
    res={}
    for nm,imp in [('gi',0),('gw8',0),('gp',9),('gs',9),('ti',0),('tc',9),('tsk',7)]:
        if not os.path.isdir('/tmp/an/'+nm): continue
        o,l=build(nm,imp); res[nm]=o; print(*l)
    pickle.dump(res,open('/tmp/s60.pkl','wb'))
