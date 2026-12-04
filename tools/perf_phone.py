#!/usr/bin/env python3
"""Eternal Ascent – test „telefon de buget” (ca tools/budget_phone.py din Torque Empire). NU face parte din joc.
Pornește jocul în Chrome cu CPU încetinit ×6 (ca un Galaxy A05/A15), 360x800 DPR 2, eroul nemuritor, și măsoară 12 s de luptă:
  fps (aici e mai mic decât pe telefon: sandbox-ul desenează cu CPU-ul), js_ms/frame (codul jocului pe cadru, ținta < 8 ms),
  RecalcStyle / Layout pe cadru (ținta: Layout < 1 / cadru), erori JS.
Folosire:  python3 tools/perf_phone.py [story|rush]   (din rădăcina repo-ului)
"""
import asyncio, sys, json, os
ROOT=os.path.abspath(os.path.join(os.path.dirname(__file__),'..'))
from playwright.async_api import async_playwright
MODE=sys.argv[1] if len(sys.argv)>1 else 'story'
FPS_JS="""(()=>{const F=window.__F={on:false,d:[],js:[]};let last=0;const rAF=window.requestAnimationFrame.bind(window);
window.requestAnimationFrame=cb=>rAF(t=>{const a=performance.now();try{cb(t)}finally{if(F.on)F.js.push(performance.now()-a)}});
function tick(t){if(F.on&&last)F.d.push(t-last);last=t;rAF(tick)}rAF(tick)})();"""
async def main():
  async with async_playwright() as p:
    b=await p.chromium.launch()
    ctx=await b.new_context(viewport={'width':360,'height':800},device_scale_factor=2,is_mobile=True,has_touch=True)
    await ctx.add_init_script(FPS_JS)
    pg=await ctx.new_page(); errs=[]; pg.on('pageerror',lambda e:errs.append(str(e)))
    cdp=await ctx.new_cdp_session(pg)
    await pg.goto('file://'+ROOT+'/index.html'); await pg.wait_for_timeout(5000)
    await pg.get_by_text('SKIP').click(); await pg.wait_for_timeout(800)
    await pg.evaluate("()=>{ document.querySelectorAll('.panelwrap').forEach(e=>e.hidden=true); setInterval(()=>{ if(C.hero){ C.hero.hp=C.hero.maxHp=1e9 } },50); }")
    if os.environ.get('OP'): await pg.evaluate("()=>{ P_.drone={lv:30,f:0}; P_.op={lv:+(%s)}; P_.tutOp=1; droneReset() }" % os.environ['OP'])   # v0.257: cu OUTPOST (OP=nivelul)
    if os.environ.get('AWN'): await pg.evaluate("()=>{ awnI().s=+(%s); P_.tutOp=1; awnApply(); if(window.PHX){ PHX.cd=5; C.phxCd=.5 } }" % os.environ['AWN'])   # Awakening (★N, Phoenix des)
    if MODE=='rush': await pg.evaluate("dgStart('rush')")
    await pg.wait_for_timeout(2500)
    await cdp.send('Performance.enable'); await cdp.send('Emulation.setCPUThrottlingRate',{'rate':6})
    m0={x['name']:x['value'] for x in (await cdp.send('Performance.getMetrics'))['metrics']}
    await pg.evaluate("__F.on=true"); await pg.wait_for_timeout(12000); await pg.evaluate("__F.on=false")
    m1={x['name']:x['value'] for x in (await cdp.send('Performance.getMetrics'))['metrics']}
    F=await pg.evaluate("__F"); d=F['d'][2:]; js=F['js']
    n=len(d)
    print(MODE,'fps',round(1000*n/sum(d),1),'js_ms/frame(all cbs)',round(sum(js)/max(1,n),2),'frames',n)
    for k in ['ScriptDuration','RecalcStyleDuration','LayoutDuration','TaskDuration','RecalcStyleCount','LayoutCount','JSHeapUsedSize','Nodes']:
      v=m1.get(k,0)-(m0.get(k,0) if k not in('JSHeapUsedSize','Nodes') else 0)
      print(' ',k, round(v*1000/n,2) if 'Duration' in k else round(v/n,2) if 'Count' in k else round(v/1e6,1) if 'Heap' in k else v, '(per frame)' if 'Duration' in k or 'Count' in k else '')
    print(errs[:3])
    await b.close()
asyncio.run(main())
