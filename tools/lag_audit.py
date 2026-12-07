#!/usr/bin/env python3
"""AUDIT de lag pe tot jocul (Marius, 7 dec 2026: „verifică tot, unde mai trebuie loading sau chestii inteligente, ca pe viitor să nu mai avem probleme”).
NU face parte din joc. Chrome 360x800 DPR 2, CPU ×4, salvarea avansată (cap. CH), eroul nemuritor.
Fiecare scenariu are trace-ul lui: decodări de poze (pe firele de desen), task-uri lungi pe firul principal, timpul de intrare al paginii (pgIn).
Folosire: python3 tools/lag_audit.py [CH] [filtru]      → tabel + /tmp/lag_audit.json
Țintele: decodare max < 30 ms, task max < 60 ms (la CPU ×4), MB = memoria pozelor de pe ecran < 120. Peste = sacadare vizibilă pe telefon.
"""
import asyncio, sys, json, os, collections
ROOT=os.environ.get('EA_ROOT') or os.path.abspath(os.path.join(os.path.dirname(__file__),'..'))
from playwright.async_api import async_playwright
CH=int(sys.argv[1]) if len(sys.argv)>1 else 12
FLT=sys.argv[2] if len(sys.argv)>2 else ''
ADV=open(os.path.join(ROOT,'tools/adv_save.js')).read()
KILL="()=>{ if(C.state==='fight') alive().forEach(t=>hitEnemy(t,1e13,false,true)) }"
CLOSE="()=>{ try{ closePanel() }catch(e){} document.querySelectorAll('[id$=screen]').forEach(e=>{ if(!e.hidden) try{ pgOut(e) }catch(_){ e.hidden=true } }); }"
def page(fn): return ('page', f"()=>{{ {fn} }}", 2200)
# (nume, tip, js, ms de urmărit)
SC=[
 ('fight (luptă normală)','act',"()=>0",4000),
 ('etapă → etapă','act',KILL,4500),
 ('→ GUARDIAN (x-10)','act',"()=>{ battle=chStart(%d)+8; P_.battle=battle; }; "%CH+KILL,0),
 ('→ BOSS capitol','act',"()=>{ battle=chStart(%d)+chLen(%d)-2; }"%(CH,CH),0),
 ('→ CAPITOL NOU','act',"()=>{ battle=chStart(%d)+chLen(%d)-1; }"%(CH,CH),0),
 ('DRAGON','act',"()=>{ P_.ult.c=300; renderUlt(); castDragon() }",5000),
 ('BERSERK (HP<30%)','act',"()=>{ window.__imm=0; C.hero.hp=Math.round(C.hero.maxHp*.2); }",3500),
 ('AWAKENING ★5 (forma + Phoenix)','act',"()=>{ awnI().s=5; awnApply(); if(window.PHX){ PHX.cd=1; C.phxCd=.3 } }",6000),
 ('DUNGEON Boss Rush','act',"()=>dgStart('rush')",6000),
 ('DUNGEON Spire','act',"()=>{ if(DG) dgEnd(false,true); dgStart('spire') }",6000),
 ('DUNGEON Resource','act',"()=>{ if(DG) dgEnd(false,true); dgStart('res') }",6000),
 ('DUNGEON Companion Trial','act',"()=>{ if(DG) dgEnd(false,true); dgStart('comp') }",6000),
 ('DUNGEON Daily','act',"()=>{ if(DG) dgEnd(false,true); dgStart('daily') }",6000),
 ('ieșire dungeon → story','act',"()=>{ if(DG) dgEnd(false,true) }",4000),
 ('pagina CHARACTER','page',"openChar()",2200),
 ('pagina BAG','page',"openBag()",2200),
 ('pagina GOLEM (pets)','page',"openPets()",2200),
 ('pagina ȚESTOASĂ (drones)','page',"openDrones()",2200),
 ('pagina DRAGON','page',"openDragon()",2200),
 ('pagina LUMI','page',"openLumi()",2200),
 ('pagina AWAKEN','page',"openAwaken()",2200),
 ('pagina SETS','page',"openSets()",2200),
 ('pagina DUNGEONS','page',"openDungeons()",2200),
 ('pagina RANKING','page',"openRanking()",2200),
 ('pagina RUNE FORGE','page',"openRune()",2200),
 ('pagina EGG MERGE','page',"openEgg()",2200),
 ('pagina ACHIEVEMENTS','page',"openAch()",2200),
 ('pagina PROFILE','page',"openProfile()",2200),
 ('pagina SHOP','page',"openShop()",2200),
 ('pagina VIP','page',"openVip()",2200),
 ('pagina SETTINGS','page',"openSettings()",2200),
 ('pagina FAST AFK','page',"openFastAfk()",2200),
 ('pagina STAGE SELECT','page',"openStageSel()",2200),
]
WS=r'''async()=>{ const S={}; document.querySelectorAll('body *').forEach(n=>{ let vis=true,p=n; while(p&&p!==document.body){ const c=getComputedStyle(p); if(c.display==='none'||c.visibility==='hidden'||p.hidden){vis=false;break} p=p.parentElement } if(!vis) return;
   [getComputedStyle(n).backgroundImage,getComputedStyle(n,'::before').backgroundImage,getComputedStyle(n,'::after').backgroundImage].join(' ').replace(/url\(["']?([^"')]+)["']?\)/g,(m,u)=>{ S[u]=1 }) ; if(n.tagName==='IMG'&&n.src) S[n.src]=1 });
  const out=[]; for(const u of Object.keys(S)){ if(u.startsWith('data:')) continue; const im=new Image(); im.src=u; try{ await im.decode() }catch(e){ continue } out.push([u.split('/').slice(-2).join('/'), Math.round(im.naturalWidth*im.naturalHeight*4/1e5)/10]) }
  out.sort((a,b)=>b[1]-a[1]); return [Math.round(out.reduce((a,b)=>a+b[1],0)), out.slice(0,14)] }'''
FOLLOW_KILL={'→ GUARDIAN (x-10)','→ BOSS capitol','→ CAPITOL NOU'}
async def main():
  async with async_playwright() as p:
    b=await p.chromium.launch()
    ctx=await b.new_context(viewport={'width':360,'height':800},device_scale_factor=2,is_mobile=True,has_touch=True)
    pg=await ctx.new_page(); errs=[]; pg.on('pageerror',lambda e:errs.append(str(e)[:160]))
    cdp=await ctx.new_cdp_session(pg)
    # PORNIREA: de la încărcare până la prima luptă
    ev=[]; done=[None]
    def on_data(m): ev.extend(m['value'])
    cdp.on('Tracing.dataCollected',on_data)
    async def tr_start():
      ev.clear(); done[0]=asyncio.get_event_loop().create_future()
      await cdp.send('Tracing.start',{'categories':'devtools.timeline,disabled-by-default-devtools.timeline','transferMode':'ReportEvents'})
    cdp.on('Tracing.tracingComplete',lambda m: done[0].set_result(1))
    async def tr_end():
      await cdp.send('Tracing.end'); await done[0]
      if FLT: json.dump(ev,open('/tmp/lag_last.json','w'))
      E=[x for x in ev if 'ts' in x and x.get('ph')=='X' and 'dur' in x]
      main=None
      for x in ev:
        if x.get('name')=='thread_name' and x.get('args',{}).get('name')=='CrRendererMain': main=(x['pid'],x['tid'])
      dec=[x['dur']/1000 for x in E if x['name']=='ImageDecodeTask']
      tasks=[x['dur']/1000 for x in E if x['name']=='RunTask' and (x['pid'],x['tid'])==main]
      big=sorted([x for x in E if x['name']=='RunTask' and (x['pid'],x['tid'])==main and x['dur']>60000],key=lambda x:-x['dur'])[:3]
      top=collections.Counter()
      for t in big:
        for x in E:
          if (x['pid'],x['tid'])==main and t['ts']<=x['ts']<=t['ts']+t['dur'] and x['name'] in('FunctionCall','UpdateLayoutTree','Layout','ParseHTML','Paint','MajorGC'):
            d=x.get('args',{}).get('data',{}); k=x['name'] if x['name']!='FunctionCall' else 'fn %s:%s'%(d.get('functionName') or '?',d.get('lineNumber'))
            top[k]+=x['dur']/1000
      return {'top':[(k,round(v)) for k,v in top.most_common(5)],'dec_sum':round(sum(dec)),'dec_max':round(max(dec or [0])),'dec_n30':sum(1 for d in dec if d>30),
              'task_max':round(max(tasks or [0])),'task_n60':sum(1 for d in tasks if d>60)}
    R=[]
    await tr_start()
    await pg.goto('file://'+ROOT+'/index.html'); await pg.wait_for_timeout(5000)
    await pg.evaluate("window.ADV={ch:%d,lv:90}"%CH); await pg.evaluate(ADV)
    await pg.evaluate("enterGame()"); await pg.wait_for_timeout(3000)
    r=await tr_end(); r['MB']=(await pg.evaluate(WS))[0]; R.append(('PORNIRE (load → luptă)',r,None)); print(R[-1],flush=True)
    await pg.evaluate("()=>{ document.querySelectorAll('.panelwrap,.tut,.tutbox').forEach(e=>e.hidden=true); try{ P_.tut=1; tutEnd&&tutEnd() }catch(e){} setInterval(()=>{ if(C.hero&&!window.__lowhp){ C.hero.hp=C.hero.maxHp=Math.max(C.hero.maxHp,1e9) } },50); P_.ult.auto=false; P_.best=Math.max(P_.best,chStart(%d)+60) }"%(CH+1))
    await pg.wait_for_timeout(8000)
    await cdp.send('Emulation.setCPUThrottlingRate',{'rate':4})
    for name,kind,js,ms in SC:
      if FLT and FLT.lower() not in name.lower(): continue
      if 'BERSERK' in name: await pg.evaluate("window.__lowhp=1")
      else: await pg.evaluate("window.__lowhp=0")
      await tr_start()
      try:
        await pg.evaluate(js)
        if name in FOLLOW_KILL:
          await pg.wait_for_timeout(200); await pg.evaluate(KILL); ms=5000
      except Exception as e: errs.append(name+': '+str(e)[:120])
      await pg.wait_for_timeout(ms)
      pgT=None
      if kind=='page':
        pgT=await pg.evaluate("(window.__pgT||[]).slice(-1)[0]||null")
      r=await tr_end()
      try: r['MB']=(await pg.evaluate(WS))[0]
      except Exception as e: r['MB']=-1
      R.append((name,r,pgT)); print(R[-1],flush=True)
      if kind=='page':
        await pg.evaluate(CLOSE); await pg.wait_for_timeout(900)
      await pg.evaluate("window.__lowhp=0")
    json.dump(R,open('/tmp/lag_audit.json','w'),ensure_ascii=False)
    print('\n%-34s %8s %8s %6s %8s %6s %5s %s'%('scenariu','dec_sum','dec_max','>30ms','task_max','>60ms','MB','pgIn'))
    for n,r,t in R:
      bad=' ⚠' if r['dec_max']>30 or r['task_max']>60 else ''
      bad=bad or (' ⚠' if r.get('MB',0)>120 else '')
      print('%-34s %8d %8d %6d %8d %6d %5d %s%s'%(n,r['dec_sum'],r['dec_max'],r['dec_n30'],r['task_max'],r['task_n60'],r.get('MB',0),t or '',bad))
    print()
    for n,r,t in R:
      if r['task_max']>60: print(n,'→',r['top'])
    print('erori JS:',errs[:8] or 'none')
    await b.close()
asyncio.run(main())
