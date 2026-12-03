// Salvare de jucător avansat pentru teste (Marius 3 dec 2026) – ca Sisyphus: Lv.78, Dragon Lord, cap. 8, forge +40, bag plin.
// Folosire: page.evaluate(open('tools/adv_save.js').read()) după încărcare, ÎNAINTE de enterGame(). Parametri opționali: window.ADV={ch,lv,cls,forge}.
(()=>{ const A=Object.assign({ch:8,lv:78,cls:4,forge:40,bag:100},window.ADV||{});
  window.__noSave=1; window.EA_TEST_NOLB=1;
  Object.assign(P_,{tut:1,tutDrg:1,tutRf:1,tutPet:1,best:chStart(A.ch)+5,battle:chStart(A.ch)+5,level:A.lv,cls:A.cls,xp:0,gold:573000,stones:29400,fd:2000,
    pet:{lv:Math.min(150,12*A.ch),f:Math.min(2,Math.floor(12*A.ch/50))},drone:{lv:Math.min(150,10*A.ch),f:Math.min(2,Math.floor(10*A.ch/50))},
    drg:{lv:Math.min(60,3+2*A.ch),col:0},dem:0,asg:-1,aeq:true,bag:[],eq:{},sf:{}});
  const R=[2,3,2,3,3,2,3,2];
  SLOTS.forEach((k,i)=>{ const it=rollItem(k,R[i],A.ch); P_.bag.push(it); equip(it.id); P_.sf[k]=A.forge });
  for(let i=0;i<A.bag;i++) P_.bag.push(rollItem(pick(SLOTS),[0,0,1,1,1,2,2,3][i%8],Math.max(1,A.ch-(i%3))));
  return {pow:heroPower(heroStats()),bag:P_.bag.length,ch:A.ch} })()
