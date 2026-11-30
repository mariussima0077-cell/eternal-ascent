# Face iconița aplicației și ecranul de pornire (splash) Android din pozele jocului.
# Folosire: python3 tools/android_icons.py <poza_iconita> <poza_splash>
import sys, os
from PIL import Image
R = os.path.join(os.path.dirname(__file__), '..', 'android-app', 'android', 'app', 'src', 'main', 'res')
BG = (11, 7, 8)
icon = Image.open(sys.argv[1]).convert('RGBA')
w, h = icon.size; s = min(w, h)
icon = icon.crop(((w - s) // 2, (h - s) // 2, (w + s) // 2, (h + s) // 2))
for d, n in {'mdpi': 48, 'hdpi': 72, 'xhdpi': 96, 'xxhdpi': 144, 'xxxhdpi': 192}.items():
    p = os.path.join(R, 'mipmap-' + d); os.makedirs(p, exist_ok=True)
    sq = Image.new('RGBA', (n, n), BG + (255,)); sq.alpha_composite(icon.resize((n, n), Image.LANCZOS))
    sq.convert('RGB').save(os.path.join(p, 'ic_launcher.png'))
    m = Image.new('L', (n * 4, n * 4), 0)
    from PIL import ImageDraw
    ImageDraw.Draw(m).ellipse((0, 0, n * 4 - 1, n * 4 - 1), fill=255)
    rnd = sq.copy(); rnd.putalpha(m.resize((n, n), Image.LANCZOS)); rnd.save(os.path.join(p, 'ic_launcher_round.png'))
    f = int(n * 108 / 48); fg = Image.new('RGBA', (f, f), BG + (255,))
    inner = int(f * 66 / 108); fg.alpha_composite(icon.resize((inner, inner), Image.LANCZOS), ((f - inner) // 2, (f - inner) // 2))
    fg.save(os.path.join(p, 'ic_launcher_foreground.png'))
sp = Image.open(sys.argv[2]).convert('RGB')
def cover(img, W, H):
    sc = max(W / img.width, H / img.height); im = img.resize((round(img.width * sc), round(img.height * sc)), Image.LANCZOS)
    return im.crop(((im.width - W) // 2, (im.height - H) // 2, (im.width - W) // 2 + W, (im.height - H) // 2 + H))
sizes = {'mdpi': (320, 480), 'hdpi': (480, 800), 'xhdpi': (720, 1280), 'xxhdpi': (960, 1600), 'xxxhdpi': (1280, 1920)}
os.makedirs(os.path.join(R, 'drawable'), exist_ok=True)
cover(sp, 480, 800).save(os.path.join(R, 'drawable', 'splash.png'))
for d, (W, H) in sizes.items():
    for o, (a, b) in (('port', (W, H)), ('land', (H, W))):
        p = os.path.join(R, f'drawable-{o}-{d}'); os.makedirs(p, exist_ok=True)
        cover(sp, a, b).save(os.path.join(p, 'splash.png'))
print('ok')
