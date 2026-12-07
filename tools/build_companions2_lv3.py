"""Forma 3 a țestoasei (#TC1/#TC3/#TC4) + golemul nivel 3 TITAN (#GC1/#GC4/#GC3/#GC5 + mersul Gemini #GC2) – 7 dec 2026.
Aceleași reguli ca build_companions2_lv2.py. Golemul se adaugă când vin planșele #GC (până atunci doar țestoasa).
Ieșire: assets/tort_f3.webp (+ assets/golem_l3.webp) + cheile tort3 / golem3 în art/comp2.json.   python3 tools/build_companions2_lv3.py"""
import os, sys, json
sys.path.insert(0,os.path.dirname(os.path.abspath(__file__)))
from build_companions2 import run_sa, box, norm, seq, atk_durs, pack, R, fixscale
os.makedirs('/tmp/c2',exist_ok=True); M=json.load(open(f'{R}/art/comp2.json'))
S=f'{R}/art/sheets/'
if os.path.exists(S+'GC1_golem_l3_idle_16.png'):
  gi=run_sa('GC1_golem_l3_idle_16.png','g3i'); b=box(gi[0]); rh=b[3]-b[1]; rcx=(b[0]+b[2])/2
  gi,_=norm(gi,rh,rcx); gi=fixscale(gi,gi[0],'golem3 idle',anim_fix=False)
  A={'idle':{'seq':seq(gi,'gi',[.07]*16,True)[0]}}
  if os.path.exists(S+'GC2_golem_l3_walk_8_gemini.png'):
    gw,kw=norm(run_sa('GC2_golem_l3_walk_8_gemini.png','g3w',4,2,'head')[:7],rh,rcx,'median'); print('walk scale',round(kw,3)); gw=fixscale(gw,gi[0],'golem3 walk')
    A['walk']={'seq':seq(gw,'gw',[.125]*7,True)[0]}
  gp,_=norm(run_sa('GC4_golem_l3_punch_16.png','g3p'),rh,rcx)
  gs,_=norm(run_sa('GC3_golem_l3_slam_16.png','g3s'),rh,rcx)
  gk,_=norm(run_sa('GC5_golem_l3_hitko_16.png','g3k'),rh,rcx)
  r0=gi[0]; gp=fixscale(gp,r0,'golem3 atk'); gs=fixscale(gs,r0,'golem3 skill'); gk=fixscale(gk,r0,'golem3 hit/ko',anim_fix=False,only=range(0,8))
  A|={'atk':{'seq':seq(gp,'gp',atk_durs(16,9),False,9)[0],'hit':9},'skill':{'seq':seq(gs,'gs',atk_durs(16,9),False,9)[0],'hit':9},
   'hurt':{'seq':[(gk[i],.06,i) for i in range(4)]},'ko':{'seq':[(gk[i],.085,i) for i in range(4,16)]}}
  M['golem3']=pack('golem3',A,.5,f'{R}/assets/golem_l3.webp')
ti=run_sa('TC1_tort_f3_idle_16.png','t3i'); b=box(ti[0]); th=b[3]-b[1]; tcx=(b[0]+b[2])/2
ti,_=norm(ti,th,tcx); tc,_=norm(run_sa('TC3_tort_f3_cannon_16.png','t3c'),th,tcx); tk,_=norm(run_sa('TC4_tort_f3_starfall_16.png','t3k'),th,tcx)
r0=ti[0]; ti=fixscale(ti,r0,'tort3 idle',anim_fix=False); tc=fixscale(tc,r0,'tort3 atk'); tk=fixscale(tk,r0,'tort3 skill')
kd=[.08]*16; kd[6]=kd[9]=kd[12]=.1
B={'idle':{'seq':seq(ti,'ti',[.075]*16,True)[0]},'atk':{'seq':seq(tc,'tc',atk_durs(16,9),False,9)[0],'hit':9},
   'skill':{'seq':seq(tk,'tk',kd,False,13)[0],'shots':[7,10,13]}}
M['tort3']=pack('tort3',B,.5,f'{R}/assets/tort_f3.webp')
json.dump(M,open(f'{R}/art/comp2.json','w'))
print(json.dumps({k:{a:len(v['f']) for a,v in m['anims'].items()}|{'cw':m['cw'],'ch':m['ch'],'cols':m['cols'],'rows':m['rows'],'bodyH':m['bodyH']} for k,m in M.items()}))
