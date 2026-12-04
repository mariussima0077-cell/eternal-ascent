"""(rec_battle) Filmează o luptă cu BOSSUL capitolului 8 (eroul nemuritor, bossul nu moare), dragonul pornit la secunda CAST_AT.
Bazat pe rec_skill:
Filmează un skill la 60 fps EXACT (Playwright clock: timpul jocului avansează câte 1/60 s între poze), pentru demo-uri și verificare cadru cu cadru.
Folosire: python3 tools/rec_skill.py ROOT_REPO out_dir [secunde] [js_cast]
  ROOT_REPO = folderul cu index.html (ex. repo-ul curent sau un worktree cu main), out_dir = unde se scriu f_0000.jpg ...
  js_cast = codul care pornește skillul (implicit dragonul: P_.ult.c=100; castDragon()).
Telefon simulat 360x760 (dpr 2), salvarea avansată (tools/adv_save.js)."""
import sys, os, asyncio, mimetypes
from playwright.async_api import async_playwright
ROOT=os.path.abspath(sys.argv[1]); OUT=sys.argv[2]; SEC=float(sys.argv[3]) if len(sys.argv)>3 else 4.6
CAST="P_.ult.c=100; castDragon(); 'cast '+document.querySelectorAll('.dragonfx').length"
CAST_AT=float(sys.argv[4]) if len(sys.argv)>4 else 6.0
ADV=open(os.path.join(os.path.dirname(os.path.abspath(__file__)),'adv_save.js')).read()
os.makedirs(OUT,exist_ok=True)
async def serve(route):
    u=route.request.url.split('://',1)[1].split('/',1)[1].split('?')[0] or 'index.html'
    p=os.path.join(ROOT,u)
    if os.path.isfile(p): await route.fulfill(path=p,content_type=mimetypes.guess_type(p)[0] or 'application/octet-stream')
    else: await route.fulfill(status=404,body='')
async def main():
    async with async_playwright() as p:
        b=await p.chromium.launch(); ctx=await b.new_context(viewport={'width':360,'height':760},device_scale_factor=2,service_workers='block')
        await ctx.route('http://ea.test/**',serve)
        await ctx.route(lambda u: not u.startswith('http://ea.test/') and u.startswith('http'),lambda r: r.abort())
        pg=await ctx.new_page(); errs=[]; pg.on('pageerror',lambda e:errs.append(str(e)[:300]))
        import datetime; T0=datetime.datetime.now(); await pg.clock.install(time=T0); await pg.clock.pause_at(T0+datetime.timedelta(seconds=1))   # timpul jocului merge DOAR cu run_for (nu curge cât se face poza)
        await pg.goto('http://ea.test/index.html'); await pg.clock.run_for(4000); await pg.wait_for_timeout(800)
        await pg.evaluate(ADV); await pg.evaluate("P_.battle=chStart(8)+chLen(8); P_.best=Math.max(P_.best,P_.battle); Object.assign(P_,{tut:1,tutDrg:1,tutEg:1,tutLumi:1,tutOp:1,tutRf:1}); P_.ult.auto=false; QA.man=true; S.q='high'; applyGfx(); try{sessionStorage.removeItem('ea_qa')}catch(e){} enterGame(); 1")
        ok=False
        for _ in range(400):   # până când un monstru stă în fața eroului
            await pg.clock.run_for(100)
            r=await pg.evaluate("(()=>{ try{ const a=alive(); P_.ult.c=0; return C.state==='fight' && a.length>=1 && a[0].rank==='boss' && !gameEl.hidden && !gameEl.classList.contains('bossin') && onStage(a[0]) && a[0].x<=slotX(0,a[0])+60 }catch(e){ return false } })()")
            if r: ok=True; break
        print('in front:',ok); await pg.clock.run_for(600)
        print(await pg.evaluate("alive().forEach(g=>{ g.hp=g.max=1e15 }); QA.man=true; S.q='high'; applyGfx(); 'tanky q='+S.q"))   # monștrii nu mor în timpul filmării
        n=int(SEC*60)
        for i in range(n):
            if i==int(CAST_AT*60): print('cast', await pg.evaluate(CAST))
            if i%20==0: await pg.evaluate("C.hero.hp=C.hero.maxHp; alive().forEach(g=>{ if(g.hp<g.max*.5) g.hp=g.max }); 1")
            await pg.clock.run_for(17 if i%3 else 16)   # 16,17,17 ms = 60 fps
            await pg.wait_for_timeout(30)   # timp REAL ca Chrome să deseneze cadrul (altfel poza vine cu întârziere)
            await pg.screenshot(path=f'{OUT}/f_{i:04d}.png')
        print('fxnx:', await pg.evaluate("[...document.querySelectorAll('.fxnx')].map(o=>o.parentNode.className.split(' ')[0]+':'+o.style.opacity).join(' ')"))
        print('frames',n,'JS ERRORS:',errs[:8] or 'none'); await b.close()
asyncio.run(main())
