"""Test cu timpul ACCELERAT (Marius 3 dec 2026): Playwright clock – setTimeout / rAF / Date merg cât vrem, fără să așteptăm.
Folosire: python3 tools/ff_test.py steps.json out_prefix   (serverul local: python3 -m http.server 8765 din repo)
Pași: "WAIT<ms>" (timp real), "FF<ms>" (timp de joc accelerat), "SHOT<nume>", "ADV" (salvarea avansată), altceva = JS evaluat (rezultatul se afișează)."""
import sys, json, asyncio, os
from playwright.async_api import async_playwright
ADV=open(os.path.join(os.path.dirname(__file__),'adv_save.js')).read()
async def main(steps,out):
    async with async_playwright() as p:
        b=await p.chromium.launch(); pg=await b.new_page(viewport={'width':360,'height':760},device_scale_factor=2)
        errs=[]; pg.on('pageerror',lambda e:errs.append(str(e)[:300]))
        await pg.clock.install()
        await pg.goto('http://localhost:8765/index.html'); await pg.clock.run_for(4000); await pg.wait_for_timeout(500)
        for i,s in enumerate(steps):
            if s.startswith('WAIT'): await pg.wait_for_timeout(int(s[4:])); continue
            if s.startswith('FF'):
                n=int(s[2:])
                while n>0: k=min(n,1000); await pg.clock.run_for(k); n-=k
                continue
            if s.startswith('SHOT'): await pg.screenshot(path=f'{out}_{s[4:]}.png'); continue
            if s=='ADV': s=ADV
            try: r=await pg.evaluate(s)
            except Exception as e: r='EXC '+str(e)[:300]
            if r is not None: print(i, r if isinstance(r,str) else json.dumps(r))
        print('JS ERRORS:', errs[:10] or 'none'); await b.close()
asyncio.run(main(json.load(open(sys.argv[1])),sys.argv[2]))
