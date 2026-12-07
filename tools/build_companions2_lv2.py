"""Forma 2 a țestoasei (#TB1/#TB3/#TB4) + golemul nivel 2 (#GB1/#GB4/#GB3/#GB5 + mersul Gemini #GB2, cadrele 1-7) – 7 dec 2026.
Aceleași reguli ca build_companions2.py (aceeași mărime în toate animațiile, 60 fps: bucle ×2 dacă warp_err ≤ 12, lovitura curată).
Ieșire: assets/golem_l2.webp, assets/tort_f2.webp + cheile golem2 / tort2 în art/comp2.json.   python3 tools/build_companions2_lv2.py"""
import os, sys, json
sys.path.insert(0,os.path.dirname(os.path.abspath(__file__)))
from build_companions2 import run_sa, box, norm, seq, atk_durs, pack, R, fixscale
os.makedirs('/tmp/c2',exist_ok=True); M=json.load(open(f'{R}/art/comp2.json'))
gi=run_sa('GB1_golem_l2_idle_16.png','g2i'); b=box(gi[0]); rh=b[3]-b[1]; rcx=(b[0]+b[2])/2
gi,_=norm(gi,rh,rcx)
gw,kw=norm(run_sa('GB2_golem_l2_walk_8_gemini.png','g2w',4,2,'head')[:7],rh,rcx,'median'); print('walk scale',round(kw,3))
gp,_=norm(run_sa('GB4_golem_l2_punch_16.png','g2p'),rh,rcx)
gs,_=norm(run_sa('GB3_golem_l2_slam_16.png','g2s'),rh,rcx)
gk,_=norm(run_sa('GB5_golem_l2_hitko_16.png','g2k'),rh,rcx)
r0=gi[0]; gi=fixscale(gi,r0,'golem2 idle',anim_fix=False); gw=fixscale(gw,r0,'golem2 walk'); gp=fixscale(gp,r0,'golem2 atk'); gs=fixscale(gs,r0,'golem2 skill'); gk=fixscale(gk,r0,'golem2 hit/ko',anim_fix=False,only=range(0,8))
A={'idle':{'seq':seq(gi,'gi',[.07]*16,True)[0]},'walk':{'seq':seq(gw,'gw',[.125]*7,True)[0]},
   'atk':{'seq':seq(gp,'gp',atk_durs(16,9),False,9)[0],'hit':9},'skill':{'seq':seq(gs,'gs',atk_durs(16,9),False,9)[0],'hit':9},
   'hurt':{'seq':[(gk[i],.06,i) for i in range(4)]},'ko':{'seq':[(gk[i],.085,i) for i in range(4,16)]}}
M['golem2']=pack('golem2',A,.5,f'{R}/assets/golem_l2.webp')
ti=run_sa('TB1_tort_f2_idle_16.png','t2i'); b=box(ti[0]); th=b[3]-b[1]; tcx=(b[0]+b[2])/2
ti,_=norm(ti,th,tcx); tc,_=norm(run_sa('TB3_tort_f2_cannon_16.png','t2c'),th,tcx); tk,_=norm(run_sa('TB4_tort_f2_starfall_16.png','t2k'),th,tcx)
r0=ti[0]; ti=fixscale(ti,r0,'tort2 idle',anim_fix=False); tc=fixscale(tc,r0,'tort2 atk'); tk=fixscale(tk,r0,'tort2 skill')
kd=[.08]*16; kd[6]=kd[9]=kd[12]=.1
B={'idle':{'seq':seq(ti,'ti',[.075]*16,True)[0]},'atk':{'seq':seq(tc,'tc',atk_durs(16,9),False,9)[0],'hit':9},
   'skill':{'seq':seq(tk,'tk',kd,False,13)[0],'shots':[7,10,13]}}
M['tort2']=pack('tort2',B,.5,f'{R}/assets/tort_f2.webp')
json.dump(M,open(f'{R}/art/comp2.json','w'))
print(json.dumps({k:{a:len(v['f']) for a,v in m['anims'].items()}|{'cw':m['cw'],'ch':m['ch'],'cols':m['cols'],'rows':m['rows'],'bodyH':m['bodyH']} for k,m in M.items()}))
