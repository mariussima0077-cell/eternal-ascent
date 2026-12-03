"""Test anti-FLASH (Marius 3 dec 2026: „când deschid pagini pâlpâie ceva”): filmează (CDP screencast, CPU ×4)
fiecare pagină când se deschide și caută cadre în care ecranul se golește / se întunecă și apoi revine.
Folosire: python3 tools/flash_test.py out_dir [cold]   (cold = fără pozele deja decodate, ca la prima deschidere pe telefon)"""
import sys, os, asyncio, base64, json, mimetypes
from playwright.async_api import async_playwright
from PIL import Image, ImageStat
import io
ROOT=os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
ADV=open(os.path.join(ROOT,'tools','adv_save.js')).read()
OUT=sys.argv[1]; os.makedirs(OUT,exist_ok=True)
PAGES=[('char',"openChar()","closeAllX()"),('bag',"openBag()","closeAllX()"),('pets',"openPets()","closeAllX()"),
 ('drones',"openDrones()","closeAllX()"),('dung',"openDungeons()","closeAllX()"),('dragon',"openDragon()","closeAllX()"),
 ('rank',"openRanking()","closeAllX()"),('rune',"openRune()","closeAllX()"),('egg',"openEgg()","closeAllX()"),
 ('ach',"openAch()","closeAllX()"),('sets',"openSets()","closeAllX()"),('settings',"openSettings()","closeAllX()")]
CLOSE="""window.closeAllX=()=>{document.querySelectorAll('[id$=screen]').forEach(s=>{ if(!s.hidden){ const c=s.querySelector('.close,[id$=Close],.xclose,.back'); if(c) c.click(); s.hidden=true } });
 const w=document.getElementById('panelWrap'); if(w&&!w.hidden){ w.hidden=true } document.body.className=document.body.className.replace(/\\b\\w+open\\b/g,'') }"""
async def serve(route):
    u=route.request.url.split('://',1)[1].split('/',1)[1].split('?')[0] or 'index.html'
    p=os.path.join(ROOT,u)
    if os.path.isfile(p):
        body=open(p,'rb').read()
        if len(sys.argv)>2 and sys.argv[2]=='slow' and not p.endswith(('.html','.js')): await asyncio.sleep(.15)
        await route.fulfill(body=body,content_type=mimetypes.guess_type(p)[0] or 'application/octet-stream')
    else: await route.fulfill(status=404,body='')
def lum(b): im=Image.open(io.BytesIO(b)).convert('L').resize((90,190)); return im
async def main():
    async with async_playwright() as p:
        br=await p.chromium.launch(); ctx=await br.new_context(viewport={'width':360,'height':760},device_scale_factor=2,service_workers='block')
        await ctx.route('http://ea.test/**',serve); await ctx.route(lambda u: not u.startswith('http://ea.test/') and u.startswith('http'),lambda r: r.abort())
        pg=await ctx.new_page(); errs=[]; pg.on('pageerror',lambda e:errs.append(str(e)[:200]))
        await pg.goto('http://ea.test/index.html'); await pg.wait_for_timeout(6000)
        print(await pg.evaluate(ADV)); await pg.evaluate("try{P_.tut=1}catch(e){}"); await pg.evaluate("try{enterGame()}catch(e){String(e)}"); await pg.wait_for_timeout(16000)
        await pg.evaluate(CLOSE)
        cdp=await ctx.new_cdp_session(pg); await cdp.send('Emulation.setCPUThrottlingRate',{'rate':float(os.environ.get('CPU','4'))})
        frames=[]
        def on(f):
            frames.append((f['metadata']['timestamp'],f['data'])); asyncio.ensure_future(cdp.send('Page.screencastFrameAck',{'sessionId':f['sessionId']}))
        cdp.on('Page.screencastFrame',on)
        report={}
        for name,op,cl in PAGES:
            frames.clear()
            await cdp.send('Page.startScreencast',{'format':'jpeg','quality':60,'maxWidth':360,'maxHeight':760,'everyNthFrame':1})
            await pg.wait_for_timeout(250)
            try: await pg.evaluate(op)
            except Exception as e: print(name,'ERR',str(e)[:120])
            await pg.wait_for_timeout(1400)
            await cdp.send('Page.stopScreencast')
            fr=list(frames); ims=[lum(base64.b64decode(d)) for t,d in fr]
            m=[ImageStat.Stat(i).mean[0] for i in ims]
            # flash = un cadru mult mai întunecat / gol decât cel final și cel de dinainte
            final=m[-1] if m else 0; dips=[(k,round(v,1)) for k,v in enumerate(m) if k>0 and v<final*.6 and v<m[0]*.8]
            d=os.path.join(OUT,name); os.makedirs(d,exist_ok=True)
            for k,(t,data) in enumerate(fr): open(f'{d}/{k:03d}.jpg','wb').write(base64.b64decode(data))
            # v0.257: „apare încă o dată” – după ce a ajuns la imaginea finală, nu mai are voie să se schimbe mult (re-intrare)
            o_=next((k for k,v in enumerate(m) if abs(v-m[0])>4),None); reent=0
            if o_ is not None:
                mm=m[o_:]; r_=next((i for i,x in enumerate(mm) if abs(x-mm[-1])<3),None)
                if r_ is not None: reent=max(abs(x-mm[-1]) for x in mm[r_:])
            if reent>6: print('   RE-INTRARE! pagina mai apare o dată (abatere',round(reent),')')
            report[name]={'n':len(fr),'mean':[round(x) for x in m],'dips':dips[:8],'open':next((k for k,v in enumerate(m) if abs(v-m[0])>4),None)}
            o=report[name]['open']; print(name,len(fr),'deschis la cadrul',o,'(~%d ms)'%(o*16) if o else '','min după deschidere',min(m[o:]) if o else '-','dips',dips[:4])
            # închiderea: fără cadre negre / goale (fantoma se stinge peste joc)
            frames.clear(); await cdp.send('Page.startScreencast',{'format':'jpeg','quality':60,'maxWidth':360,'maxHeight':760,'everyNthFrame':1})
            await pg.wait_for_timeout(120); await pg.evaluate("closeAllX()"); await pg.wait_for_timeout(700); await cdp.send('Page.stopScreencast')
            mc=[ImageStat.Stat(lum(base64.b64decode(d))).mean[0] for t,d in list(frames)]
            if mc:
                lo=min(mc); bad=lo<min(mc[0],mc[-1])*.6
                print('   închidere:',len(mc),'cadre, min',round(lo),'start',round(mc[0]),'final',round(mc[-1]),'FLASH!' if bad else 'ok')
                d2=os.path.join(OUT,name+'_close'); os.makedirs(d2,exist_ok=True)
                for k,(t,data) in enumerate(list(frames)): open(f'{d2}/{k:03d}.jpg','wb').write(base64.b64decode(data))
            ghosts=await pg.evaluate("document.querySelectorAll('.pgghost').length")
            if ghosts: print('   ATENȚIE: au rămas',ghosts,'fantome')
            await pg.wait_for_timeout(300)
        print('timp până intră pagina (ms):',await pg.evaluate('JSON.stringify(window.__pgT||[])'),'poze întârziate:',await pg.evaluate('JSON.stringify(window.__pgLate||[])')); json.dump(report,open(os.path.join(OUT,'report.json'),'w')); print('JS ERRORS:',errs[:8] or 'none'); await br.close()
asyncio.run(main())
