"""PREVIEW ★2: filmează lupta cu eroul ★2 (index.html?hero=2) pe telefon simulat 360×760: atacuri normale, skill-ul CRIMSON WAVE
(2 unde), lovit (hurt). Folosire: python3 tools/rec_hero_s2.py OUT_DIR [secunde] [fps]"""
import sys, os, asyncio, mimetypes, datetime
from playwright.async_api import async_playwright
ROOT=os.path.abspath(os.path.join(os.path.dirname(os.path.abspath(__file__)),'..')); OUT=sys.argv[1]
SEC=float(sys.argv[2]) if len(sys.argv)>2 else 9; FPS=int(sys.argv[3]) if len(sys.argv)>3 else 30
ADV=open(os.path.join(ROOT,'tools','adv_save.js')).read(); os.makedirs(OUT,exist_ok=True)
async def serve(route):
    u=route.request.url.split('://',1)[1].split('/',1)[1].split('?')[0] or 'index.html'; p=os.path.join(ROOT,u)
    if os.path.isfile(p): await route.fulfill(path=p,content_type=mimetypes.guess_type(p)[0] or 'application/octet-stream')
    else: await route.fulfill(status=404,body='')
async def main():
    async with async_playwright() as p:
        b=await p.chromium.launch(); ctx=await b.new_context(viewport={'width':360,'height':760},device_scale_factor=2,service_workers='block')
        await ctx.route('http://ea.test/**',serve); await ctx.route(lambda u: not u.startswith('http://ea.test/') and u.startswith('http'),lambda r: r.abort())
        pg=await ctx.new_page(); errs=[]; pg.on('pageerror',lambda e:errs.append(str(e)[:300]))
        T0=datetime.datetime.now(); await pg.clock.install(time=T0); await pg.clock.pause_at(T0+datetime.timedelta(seconds=1))
        await pg.goto('http://ea.test/index.html?hero=2'); await pg.clock.run_for(4000); await pg.wait_for_timeout(800)
        await pg.evaluate(ADV); await pg.evaluate("Object.assign(P_,{tut:1,tutDrg:1,tutEg:1,tutLumi:1,tutOp:1,tutRf:1}); P_.ult.auto=false; QA.man=true; S.q='high'; applyGfx(); try{sessionStorage.removeItem('ea_qa')}catch(e){} enterGame(); 1")
        print('skin',await pg.evaluate("SKIN.sheet+' ult '+ULT.frames"))
        for _ in range(400):
            await pg.clock.run_for(100)
            if await pg.evaluate("(()=>{ try{ const a=alive(); P_.ult.c=0; C.skc=0; return C.state==='fight' && a.length>=2 && a[0].x<=slotX(0,a[0])+8 }catch(e){ return false } })()"): break
        await pg.evaluate("alive().forEach(g=>{ g.hp=g.max=1e15 }); C.hero.atk=Math.max(1,C.hero.atk*0.001); C.hero.hp=C.hero.max=1e15; 1")
        n=int(SEC*FPS); step=1000/FPS; acc=0
        for i in range(n):
            t=i/FPS
            if abs(t-2.5)<1e-6 or (i==int(2.5*FPS)): print('cast',await pg.evaluate("C.skc=100; castUlt(); C.ultT>0"))
            if i==int(6.5*FPS): await pg.evaluate("play('hurt'); 1")
            acc+=step; ms=int(acc); acc-=ms; await pg.clock.run_for(ms); await pg.wait_for_timeout(25)
            await pg.screenshot(path=f'{OUT}/f_{i:04d}.jpg',type='jpeg',quality=85)
        print('frames',n,'JS ERRORS:',errs[:8] or 'none'); await b.close()
asyncio.run(main())
