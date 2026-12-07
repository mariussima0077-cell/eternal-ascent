"""Poze dintr-o luptă (telefon simulat 360×760, salvarea avansată) – pentru pozițiile erou / golem / monștri.
python3 tools/shot_battle.py ROOT out_prefix [battle_js] [sec_list]   ex: "chStart(4)+3"  "3,5,8"
"""
import sys, os, asyncio, mimetypes, datetime
from playwright.async_api import async_playwright
ROOT=os.path.abspath(sys.argv[1]); OUT=sys.argv[2]; BJS=sys.argv[3] if len(sys.argv)>3 else 'chStart(4)+3'
SECS=[float(x) for x in (sys.argv[4] if len(sys.argv)>4 else '3,5,8').split(',')]
ADV=open(os.path.join(os.path.dirname(os.path.abspath(__file__)),'adv_save.js')).read()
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
        await pg.goto('http://ea.test/index.html'); await pg.clock.run_for(4000); await pg.wait_for_timeout(800)
        await pg.evaluate(ADV); await pg.evaluate(f"P_.battle={BJS}; P_.best=Math.max(P_.best,P_.battle); Object.assign(P_,{{tut:1,tutDrg:1,tutEg:1,tutLumi:1,tutOp:1,tutRf:1}}); P_.ult.auto=false; QA.man=true; S.q='high'; applyGfx(); enterGame(); 1")
        t=0
        for s in SECS:
            await pg.clock.run_for(int((s-t)*1000)); t=s
            await pg.evaluate("C.hero&&(C.hero.hp=C.hero.maxHp); 1"); await pg.wait_for_timeout(300)
            await pg.screenshot(path=f'{OUT}_{s:g}.png')
        print('errors:',errs[:5])
        await b.close()
asyncio.run(main())
