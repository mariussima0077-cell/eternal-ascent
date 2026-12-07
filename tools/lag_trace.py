#!/usr/bin/env python3
"""Eternal Ascent – unde e lag-ul la TRECEREA între etape și la DRAGON (Marius, 7 dec 2026). NU face parte din joc.
Chrome cu CPU ×4, 360x800 DPR 2, salvarea avansată (cap. CH, implicit 12), eroul nemuritor.
Înregistrează un trace Chrome și raportează:
  - cele mai lungi cadre (>50 ms) și ce s-a întâmplat în ele (decodări de poze, JS, stil, layout, paint)
  - marcaje: STAGE (nextBattle/go2), DRAGON (castDragon / dragonFire)
Folosire: python3 tools/lag_trace.py [CH]   (din rădăcina repo-ului)
"""
import asyncio, sys, json, os, collections
ROOT=os.environ.get('EA_ROOT') or os.path.abspath(os.path.join(os.path.dirname(__file__),'..'))
from playwright.async_api import async_playwright
CH=int(sys.argv[1]) if len(sys.argv)>1 else 12
ADV=open(os.path.join(ROOT,'tools/adv_save.js')).read()
HOOK="""(()=>{ const M=window.__M=[]; const wrap=(n)=>{ const f=window[n]; if(typeof f!=='function') return; window[n]=function(){ const a=performance.now(); performance.mark('B_'+n); try{ return f.apply(this,arguments) } finally{ const d=performance.now()-a; M.push([n,Math.round(a),Math.round(d)]); performance.mark('E_'+n) } } };
  const sb=window.startBattle; window.__U=[]; window.startBattle=function(){ const r=sb.apply(this,arguments); setTimeout(()=>{ const S=new Set(); document.querySelectorAll('#arena *, #arena, #fieldBg, .field *').forEach(n=>{ const v=getComputedStyle(n).backgroundImage; (v||'').replace(/url\\(["']?([^"')]+)["']?\\)/g,(m,u)=>S.add(u.replace(location.href.replace(/index.html.*$/,''),''))) }); const p=posOf(P_.battle); window.__U.push([p.ch+'-'+p.st,[...S].filter(u=>!EA_PIN[u]&&!/data:/.test(u))]) },600); return r };
  ['nextBattle','startBattle','castDragon','dragonFire','dragonFly','stageBanner','buildField','renderStage','saveP','reward','eaWarm','showName'].forEach(wrap) })()"""
async def main():
  async with async_playwright() as p:
    b=await p.chromium.launch(args=(['--enable-gpu-rasterization','--ignore-gpu-blocklist','--use-angle=swiftshader','--enable-unsafe-swiftshader'] if os.environ.get('GPU') else []))
    ctx=await b.new_context(viewport={'width':360,'height':800},device_scale_factor=2,is_mobile=True,has_touch=True)
    pg=await ctx.new_page(); errs=[]; pg.on('pageerror',lambda e:errs.append(str(e)[:200]))
    cdp=await ctx.new_cdp_session(pg)
    await pg.goto('file://'+ROOT+'/index.html'); await pg.wait_for_timeout(5000)
    await pg.evaluate("window.ADV={ch:%d,lv:90}"%CH); print('adv',await pg.evaluate(ADV))
    await pg.evaluate("enterGame()"); await pg.wait_for_timeout(1500)
    await pg.evaluate("()=>{ document.querySelectorAll('.panelwrap').forEach(e=>e.hidden=true); setInterval(()=>{ if(C.hero){ C.hero.hp=C.hero.maxHp=1e9; C.hero.atk=Math.max(C.hero.atk,1) } },50); P_.ult.auto=false }")
    await pg.evaluate(HOOK)
    await pg.wait_for_timeout(9000)   # uiWarm etc. se termină
    await cdp.send('Emulation.setCPUThrottlingRate',{'rate':4})
    ev=[]; done=asyncio.get_event_loop().create_future()
    cdp.on('Tracing.dataCollected',lambda m: ev.extend(m['value']))
    cdp.on('Tracing.tracingComplete',lambda m: done.set_result(1))
    await cdp.send('Tracing.start',{'categories':'devtools.timeline,disabled-by-default-devtools.timeline,disabled-by-default-devtools.timeline.frame,blink.user_timing,v8','transferMode':'ReportEvents'})
    t0=await pg.evaluate("performance.now()")
    # 3 treceri de etapă (victorie forțată) + 1 dragon
    for i in range(3):
      await pg.evaluate("()=>{ alive().forEach(t=>{ t.hp=1 }); }")
      await pg.wait_for_timeout(300)
      await pg.evaluate("()=>{ if(C.state==='fight'){ alive().forEach(t=>hitEnemy(t,1e12,false,true)) } }")
      await pg.wait_for_timeout(4500)
    await pg.evaluate("()=>{ P_.ult.c=300; renderUlt(); castDragon() }")
    await pg.wait_for_timeout(5000)
    await cdp.send('Tracing.end'); await done
    M=await pg.evaluate("__M")
    print('UNPINNED', await pg.evaluate("window.__U"))
    # analiză
    main_tid=None
    for e in ev:
      if e.get('name')=='thread_name' and e['args']['name']=='CrRendererMain': main_tid=(e['pid'],e['tid'])
    tsm=[e for e in ev if e.get('name')=='navigationStart' or e.get('name')=='TracingStartedInBrowser']
    marks=[(e['name'],e['ts']) for e in ev if e.get('cat','').find('blink.user_timing')>=0 and e.get('name','').startswith(('B_','E_'))]
    base=min([t for _,t in marks] or [0])
    frames=[e for e in ev if e.get('name') in ('DrawFrame','BeginFrame') and e.get('ph') in ('I','n','X','R')]
    tasks=[e for e in ev if e.get('name')=='RunTask' and e.get('ph')=='X' and (e['pid'],e['tid'])==main_tid and e.get('dur',0)>40000]
    print('\n== MARCAJE (ms de la primul marcaj, durată ms) ==')
    for n,a,d in M:
      if a>=t0-50: print(f'  {n:12s} @{a-t0:7.0f}  {d:5d} ms')
    def inside(s,e2):
      agg=collections.Counter()
      for x in ev:
        if x.get('ph')!='X' or x['ts']<s or x['ts']>e2: continue
        nm=x.get('name')
        if nm in ('ImageDecodeTask','Decode Image','Decode LazyPixelRef','ImageFrameGenerator::decode','ParseHTML','UpdateLayoutTree','Layout','Paint','PaintImage','RasterTask','FunctionCall','EvaluateScript','MajorGC','MinorGC','V8.GCScavenger','V8.GCFinalizeMC','CompositeLayers','PrePaint','Commit','TimerFire','FireAnimationFrame','HitTest'):
          agg[nm]+=x.get('dur',0)/1000
      return agg
    print('\n== TASK-URI LUNGI pe firul principal (>40 ms) ==')
    for t in sorted(tasks,key=lambda x:x['ts']):
      rel=(t['ts']-base)/1000; agg=inside(t['ts'],t['ts']+t['dur'])
      near=[n for n,ts in marks if n.startswith('B_') and abs(ts-t['ts'])<t['dur']+20000]
      print(f"  @{rel:7.0f} {t['dur']/1000:6.1f} ms  {set(near) or ''}  "+', '.join(f'{k} {v:.0f}' for k,v in agg.most_common(6)))
    # decodări pe toate firele
    dec=collections.Counter(); decn=collections.Counter()
    for x in ev:
      if x.get('ph')=='X' and x.get('name') in ('ImageDecodeTask','Decode Image','ImageFrameGenerator::decode'):
        dec[(x['pid'],x['tid'])==main_tid]+=x['dur']/1000; decn[(x['pid'],x['tid'])==main_tid]+=1
    print('\n== DECODĂRI: pe firul principal %.0f ms (%d), pe alte fire %.0f ms (%d)' % (dec[True],decn[True],dec[False],decn[False]))
    json.dump(ev,open('/tmp/lag_trace.json','w'))
    print('erori JS:',errs[:5] or 'none')
    await b.close()
asyncio.run(main())
