import math
from PIL import Image,ImageDraw,ImageFont
src=Image.open('/tmp/c2/f/01.png').convert('RGBA')
HIPY=246
top=src.crop((0,0,520,HIPY+8))
# keyframes (thigh angle deg, +forward; knee bend deg) for 8 phases, near leg
K=[(25,5),(15,22),(0,12),(-15,6),(-25,12),(-18,45),(5,62),(22,25)]
def lerp(a,b,t):return a+(b-a)*t
def pose(ph):
    ph%=16; i=int(ph//2); t=(ph/2)-i; a=K[i]; b=K[(i+1)%8]
    return lerp(a[0],b[0],t),lerp(a[1],b[1],t)
TH,SH=54,50
def leg(d,hx,hy,ang,knee,fill,edge):
    a=math.radians(ang); kx=hx+TH*math.sin(a); ky=hy+TH*math.cos(a)
    a2=math.radians(ang-knee); ax=kx+SH*math.sin(a2); ay=ky+SH*math.cos(a2)
    for (x1,y1,x2,y2) in [(hx,hy,kx,ky),(kx,ky,ax,ay)]:
        d.line((x1,y1,x2,y2),fill=edge,width=30); d.line((x1,y1,x2,y2),fill=fill,width=24)
    d.ellipse((kx-15,ky-15,kx+15,ky+15),fill=edge); d.ellipse((kx-12,ky-12,kx+12,ky+12),fill=fill); d.ellipse((kx-5,ky-5,kx+5,ky+5),fill=(200,30,40))
    # boot pointing right, rotated with shin a little
    bx=ax; by=ay
    poly=[(bx-16,by-12),(bx+14,by-12),(bx+30,by+4),(bx+30,by+12),(bx-16,by+12)]
    d.polygon(poly,fill=edge); d.polygon([(x+ (2 if x<bx else -2),y+(2 if y<by else -2)) for x,y in poly],fill=fill)
    return by+12
cells=[]
for f in range(16):
    np_=pose(f); fp=pose(f+8)
    bob=-4*math.cos(math.radians(f*45))  # low at contact
    c=Image.new('RGBA',(520,400),(0,255,0,255)); d=ImageDraw.Draw(c)
    hx,hy=282,HIPY+bob
    # compute ground: lowest foot to baseline 362
    tmp=Image.new('RGBA',(520,600)); 
    yl=[]
    for p in (np_,fp):
        a=math.radians(p[0]);kx=hx+TH*math.sin(a);ky=hy+TH*math.cos(a);a2=math.radians(p[0]-p[1]);yl.append(ky+SH*math.cos(a2)+12)
    off=362-max(yl)
    hy+=off
    leg(d,hx-6,hy,fp[0],fp[1],(70,70,82),(25,25,30))       # far leg: dark
    c.alpha_composite(top,(0,int(bob+off)))
    d=ImageDraw.Draw(c)
    leg(d,hx+4,hy,np_[0],np_[1],(175,178,190),(30,30,36))  # near leg: light
    d.text((10,8),str(f+1),fill=(0,0,0),font=ImageFont.truetype('/usr/share/fonts/truetype/dejavu/DejaVuSans-Bold.ttf',34))
    d.line((0,363,520,363),fill=(0,140,0),width=2)
    cells.append(c.crop((90,40,470,400)))
W,H=cells[0].size
sheet=Image.new('RGB',(4*W,4*H+70),(255,255,255))
for i,c in enumerate(cells): sheet.paste(c.convert('RGB'),((i%4)*W,70+(i//4)*H))
dd=ImageDraw.Draw(sheet);dd.text((15,15),'#C3d WALK POSE GUIDE (image 2) - LIGHT leg = near, DARK leg = far (must be visible)',fill=(0,0,0),font=ImageFont.truetype('/usr/share/fonts/truetype/dejavu/DejaVuSans-Bold.ttf',30))
for i in range(1,4): dd.line((i*W,70,i*W,70+4*H),fill=(180,180,180),width=2)
for i in range(1,4): dd.line((0,70+i*H,4*W,70+i*H),fill=(180,180,180),width=2)
sheet.save('/home/claude/eternal-ascent/art/ref/C3d_walk_pose_guide.jpg',quality=90); print(sheet.size)
