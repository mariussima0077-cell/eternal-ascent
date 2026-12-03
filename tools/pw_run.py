"""Test pe telefon simulat (360 px) fără server separat: Playwright servește fișierele repo-ului direct (page.route).
Folosire: python3 tools/pw_run.py steps.json out_prefix
Pași: "WAIT<ms>", "FF<ms>" (timp accelerat), "SHOT<nume>", "ADV" (salvarea avansată), "CLICK<selector>", altceva = JS evaluat."""
import sys, json, asyncio, os, mimetypes
from playwright.async_api import async_playwright
ROOT=os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
ADV=open(os.path.join(ROOT,'tools','adv_save.js')).read()
async def serve(route):
    u=route.request.url.split('://',1)[1].split('/',1)[1].split('?')[0] or 'index.html'
    p=os.path.join(ROOT,u)
    if os.path.isfile(p):
        await route.fulfill(path=p,content_type=mimetypes.guess_type(p)[0] or 'application/octet-stream')
    else: await route.fulfill(status=404,body='')
async def main(steps,out,clock):
    async with async_playwright() as p:
        b=await p.chromium.launch(); ctx=await b.new_context(viewport={'width':360,'height':760},device_scale_factor=2,service_workers='block')
        await ctx.route('http://ea.test/**',serve)
        await ctx.route(lambda u: not u.startswith('http://ea.test/') and u.startswith('http'),lambda r: r.abort())
        pg=await ctx.new_page(); errs=[]; pg.on('pageerror',lambda e:errs.append(str(e)[:300]))
        if clock: await pg.clock.install()
        await pg.goto('http://ea.test/index.html')
        if clock: await pg.clock.run_for(4000)
        await pg.wait_for_timeout(1500)
        for i,s in enumerate(steps):
            if s.startswith('WAIT'): await pg.wait_for_timeout(int(s[4:])); continue
            if s.startswith('FF'):
                n=int(s[2:])
                while n>0: k=min(n,500); await pg.clock.run_for(k); n-=k
                continue
            if s.startswith('SHOT'): await pg.screenshot(path=f'{out}_{s[4:]}.png'); continue
            if s.startswith('CLICK'):
                try: await pg.click(s[5:],timeout=3000)
                except Exception as e: print(i,'CLICK FAIL',s[5:],str(e)[:120])
                continue
            if s=='ADV': s=ADV
            try: r=await pg.evaluate(s)
            except Exception as e: r='EXC '+str(e)[:300]
            if r is not None: print(i, r if isinstance(r,str) else json.dumps(r))
        print('JS ERRORS:', errs[:10] or 'none'); await b.close()
asyncio.run(main(json.load(open(sys.argv[1])),sys.argv[2],'--clock' in sys.argv))
