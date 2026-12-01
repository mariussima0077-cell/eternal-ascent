# #S2: butonul LEAVE (dg_leave.webp) + bannerul FLOOR CLEARED (dg_floor.webp) din art/res/S2_leave_banner.png
import numpy as np
from PIL import Image
src=np.array(Image.open('art/res/S2_leave_banner.png').convert('RGB')).astype(np.int16)
r,g,b=src[...,0],src[...,1],src[...,2]; gr=g-np.maximum(r,b)
a=np.clip(255-(gr-40)*4,0,255).astype(np.uint8)
src[...,1]=np.where(gr>-10,np.minimum(g,(r+b)//2),g)          # scoate verdele din lumini (razele mov)
full=Image.fromarray(np.dstack([np.clip(src,0,255).astype(np.uint8),a]))
for name,box,w in [('dg_leave',(30,100,740,365),360),('dg_floor',(0,358,1536,910),900)]:
    im=full.crop(box); bb=im.getchannel('A').point(lambda v:255 if v>20 else 0).getbbox(); im=im.crop(bb)
    im=im.resize((w,round(im.height*w/im.width)),Image.LANCZOS); im.save(f'assets/ui/{name}.webp',quality=90,method=6); print(name,bb,im.size)
