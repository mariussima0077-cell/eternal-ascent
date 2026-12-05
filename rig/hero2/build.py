import base64
s=open('src.html').read()
b=lambda f: base64.b64encode(open(f,'rb').read()).decode()
s=s.replace('__HERO__',b('hero.png')).replace('__SWORD__',b('sword.png')).replace('__CAPE__',b('cape.png'))
open('Eternal Ascent - erou R1 animat.html','w').write(s)
