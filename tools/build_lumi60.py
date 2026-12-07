"""LUMI la 60 fps (#LU1 idle, #LU2 STAR ORB – aruncarea pe cadrul 9, #LU3 HEAL LIGHT – lumina pe cadrul 9) – 7 dec 2026.
Aceleași reguli ca build_companions2.py (scara verificată cu SIFT, bucla ×2 dacă warp_err ≤ 12, lovitura curată). Ancora = capul (zboară).
Ieșire: assets/lumi60.webp + cheia lumi în art/comp2.json.   python3 tools/build_lumi60.py (după build_companions2*.py)"""
import os, sys, json
sys.path.insert(0,os.path.dirname(os.path.abspath(__file__)))
from build_companions2 import run_sa, box, norm, seq, atk_durs, pack, R, fixscale
os.makedirs('/tmp/c2',exist_ok=True); M=json.load(open(f'{R}/art/comp2.json'))
li=run_sa('LU1_lumi_idle_16.png','lu1',4,4,'head'); b=box(li[0]); h=b[3]-b[1]; cx=(b[0]+b[2])/2
li,_=norm(li,h,cx); r0=li[0]; li=fixscale(li,r0,'lumi idle',anim_fix=False)
la,_=norm(run_sa('LU2_lumi_star_16.png','lu2',4,4,'head'),h,cx); la=fixscale(la,r0,'lumi star')
lh,_=norm(run_sa('LU3_lumi_heal_16.png','lu3',4,4,'head'),h,cx); lh=fixscale(lh,r0,'lumi heal')
A={'idle':{'seq':seq(li,'li',[.07]*16,True)[0]},'atk':{'seq':seq(la,'la',atk_durs(16,9),False,9)[0],'hit':9},
   'heal':{'seq':seq(lh,'lh',[.07 if k<8 else .12 if k==8 else .06 for k in range(16)],False,9)[0],'hit':9}}
M['lumi']=pack('lumi',A,.5,f'{R}/assets/lumi60.webp')
json.dump(M,open(f'{R}/art/comp2.json','w'))
print({a:len(v['f']) for a,v in M['lumi']['anims'].items()}, {k:M['lumi'][k] for k in ('cw','ch','cols','rows','foot','cx','bodyH','bodyTop')})
