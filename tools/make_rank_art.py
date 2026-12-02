"""v0.202 Ranking art (drawn by Claude from Marius' existing pieces):
  assets/ui/rk/rk_bg.webp   – the RANKING page: ss_bg.webp + a podium drawn into the big panel
  assets/ui/rk/btn_rank.webp – bottom-bar button (rk15 badge + purple glow), 192x192 like btn_dung2
  assets/ui/rk/md1..3.webp   – medals for places 1-3 in the list (128x128)"""
from PIL import Image, ImageDraw, ImageFilter, ImageFont, ImageChops
import math
A = 'assets/ui/'
FONT = '/usr/share/fonts/truetype/dejavu/DejaVuSerif-Bold.ttf'

def vgrad(w, h, stops):
    im = Image.new('RGBA', (w, h))
    px = im.load()
    for y in range(h):
        t = y / max(1, h - 1)
        for i in range(len(stops) - 1):
            t0, c0 = stops[i]; t1, c1 = stops[i + 1]
            if t0 <= t <= t1:
                k = (t - t0) / max(1e-6, t1 - t0)
                c = tuple(int(c0[j] + (c1[j] - c0[j]) * k) for j in range(3)) + (255,)
                break
        for x in range(w): px[x, y] = c
    return im

def hgrad_shade(im):
    """darker on the sides – looks round / metallic"""
    w, h = im.size
    sh = Image.new('L', (w, h))
    p = sh.load()
    for x in range(w):
        t = abs(x / (w - 1) * 2 - 1)
        v = int(255 * (1 - .55 * t ** 1.6))
        for y in range(h): p[x, y] = v
    blk = Image.new('RGBA', (w, h), (10, 4, 16, 255))
    return Image.composite(im, blk, sh)

METAL = {
  'gold':   [(0, (255, 240, 170)), (.35, (238, 182, 50)), (.7, (170, 100, 18)), (1, (90, 45, 6))],
  'silver': [(0, (250, 252, 255)), (.35, (196, 206, 220)), (.7, (122, 132, 150)), (1, (60, 64, 78))],
  'bronze': [(0, (255, 214, 170)), (.35, (214, 130, 70)), (.7, (140, 70, 30)), (1, (70, 32, 12))],
}

def pedestal(w, h, metal, num):
    """stone block with a metal top, gold rim and a red gem with the place number"""
    cap = max(10, int(w * .16))
    im = Image.new('RGBA', (w, h + cap), (0, 0, 0, 0))
    # body: dark purple stone
    body = hgrad_shade(vgrad(w, h, [(0, (74, 40, 110)), (.5, (44, 22, 70)), (1, (20, 10, 34))]))
    m = Image.new('L', (w, h), 0); ImageDraw.Draw(m).rounded_rectangle([0, 0, w - 1, h - 1], radius=int(w * .05), fill=255)
    im.paste(body, (0, cap // 2), m)
    d = ImageDraw.Draw(im)
    # gold rim on the body
    d.rounded_rectangle([1, cap // 2, w - 2, cap // 2 + h - 2], radius=int(w * .05), outline=(232, 178, 60, 255), width=max(2, w // 60))
    d.rounded_rectangle([5, cap // 2 + 5, w - 6, cap // 2 + h - 6], radius=int(w * .04), outline=(120, 70, 20, 200), width=1)
    # metal top (an ellipse plate)
    top = hgrad_shade(vgrad(w, cap * 2, METAL[metal]))
    tm = Image.new('L', (w, cap * 2), 0); ImageDraw.Draw(tm).ellipse([0, 0, w - 1, cap - 1], fill=255)
    tm2 = Image.new('L', (w, cap * 2), 0); ImageDraw.Draw(tm2).rectangle([0, cap // 2, w - 1, cap], fill=255)
    tm = ImageChops.lighter(tm, Image.composite(tm2, Image.new('L', tm2.size, 0), tm2))
    tm = tm.crop((0, 0, w, cap)) if False else tm
    im.alpha_composite(Image.composite(top, Image.new('RGBA', top.size, (0, 0, 0, 0)), tm).crop((0, 0, w, cap + 4)), (0, 0))
    d.ellipse([2, 1, w - 3, cap - 2], outline=(255, 236, 160, 255), width=max(2, w // 70))
    # gem with the number
    gr = int(w * .17); cx, cy = w // 2, cap // 2 + int(h * .42)
    pts = [(cx, cy - gr), (cx + gr, cy), (cx, cy + gr), (cx - gr, cy)]
    d.polygon([(x, y + 3) for x, y in pts], fill=(0, 0, 0, 120))
    d.polygon(pts, fill=(196, 18, 30, 255), outline=(255, 214, 110, 255), width=max(2, w // 70))
    d.polygon([(cx, cy - gr + 5), (cx + gr - 6, cy), (cx, cy)], fill=(255, 90, 90, 150))
    f = ImageFont.truetype(FONT, int(gr * 1.05))
    d.text((cx, cy + 1), str(num), font=f, anchor='mm', fill=(255, 244, 214, 255), stroke_width=2, stroke_fill=(70, 6, 10, 255))
    return im

def glow(size, color, r):
    g = Image.new('RGBA', size, (0, 0, 0, 0)); ImageDraw.Draw(g).ellipse([size[0] * .15, size[1] * .15, size[0] * .85, size[1] * .85], fill=color)
    return g.filter(ImageFilter.GaussianBlur(r))

# ---------- page ----------
bg = Image.open(A + 'ss_bg.webp').convert('RGBA')   # 721x1536
W, H = bg.size
# podium inside the big panel (panel: x 6.5..93.5 %, y 22..72.6 %)
pod = Image.new('RGBA', (W, H), (0, 0, 0, 0))
pod.alpha_composite(glow((int(W * .5), int(H * .16)), (170, 90, 255, 150), 30), (int(W * .25), int(H * .225)))
rays = Image.new('RGBA', (W, H), (0, 0, 0, 0)); rd = ImageDraw.Draw(rays)
cx, cy = W * .5, H * .285
for i in range(18):
    a = i / 18 * math.pi * 2
    rd.polygon([(cx, cy), (cx + math.cos(a - .06) * 260, cy + math.sin(a - .06) * 260), (cx + math.cos(a + .06) * 260, cy + math.sin(a + .06) * 260)], fill=(255, 210, 120, 26))
rays = rays.filter(ImageFilter.GaussianBlur(3))
m = Image.new('L', (W, H), 0); ImageDraw.Draw(m).rectangle([int(W * .075), int(H * .228), int(W * .925), int(H * .395)], fill=255)
pod.alpha_composite(Image.composite(rays, Image.new('RGBA', (W, H), (0, 0, 0, 0)), m.filter(ImageFilter.GaussianBlur(8))))
pw = int(W * .25)
for (fx, top, metal, n) in [(.5, .332, 'gold', 1), (.235, .352, 'silver', 2), (.765, .364, 'bronze', 3)]:
    bottom = .405
    ph = int(H * (bottom - top))
    p = pedestal(pw, ph, metal, n)
    sh = Image.new('RGBA', (pw + 30, 40), (0, 0, 0, 0)); ImageDraw.Draw(sh).ellipse([0, 0, pw + 29, 39], fill=(0, 0, 0, 150))
    pod.alpha_composite(sh.filter(ImageFilter.GaussianBlur(6)), (int(W * fx - pw / 2 - 15), int(H * bottom) - 12))
    pod.alpha_composite(p, (int(W * fx - pw / 2), int(H * top) - p.size[1] + ph))
# a thin gold divider under the podium (top of the list)
dv = Image.new('RGBA', (W, 20), (0, 0, 0, 0)); dd = ImageDraw.Draw(dv)
y0 = 10; x0, x1 = int(W * .1), int(W * .9)
dd.line([(x0, y0), (x1, y0)], fill=(232, 178, 60, 255), width=3)
dd.line([(x0 + 10, y0 + 4), (x1 - 10, y0 + 4)], fill=(120, 70, 20, 200), width=1)
g = 9; dd.polygon([(W / 2, y0 - g), (W / 2 + g, y0), (W / 2, y0 + g), (W / 2 - g, y0)], fill=(196, 18, 30, 255), outline=(255, 214, 110, 255))
pod.alpha_composite(dv, (0, int(H * .412) - 10))
bg.alpha_composite(pod)
bg.convert('RGB').save(A + 'rk/rk_bg.webp', quality=88, method=6)

# ---------- bottom-bar button ----------
S = 192
btn = Image.new('RGBA', (S, S), (0, 0, 0, 0))
btn.alpha_composite(glow((S, S), (160, 80, 255, 170), 16))
b15 = Image.open(A + 'rank/rk15.webp').convert('RGBA').resize((176, 176), Image.LANCZOS)
btn.alpha_composite(b15, (8, 6))
btn.save(A + 'rk/btn_rank.webp', quality=92, method=6)

# ---------- medals 1-3 ----------
for n, metal in [(1, 'gold'), (2, 'silver'), (3, 'bronze')]:
    s = 128; md = Image.new('RGBA', (s, s), (0, 0, 0, 0)); d = ImageDraw.Draw(md)
    # ribbon tails
    d.polygon([(34, 70), (54, 70), (46, 124), (36, 112), (26, 118)], fill=(150, 20, 34, 255), outline=(255, 214, 110, 255))
    d.polygon([(74, 70), (94, 70), (102, 118), (92, 112), (82, 124)], fill=(150, 20, 34, 255), outline=(255, 214, 110, 255))
    disc = hgrad_shade(vgrad(96, 96, METAL[metal]))
    mm = Image.new('L', (96, 96), 0); ImageDraw.Draw(mm).ellipse([0, 0, 95, 95], fill=255)
    md.paste(disc, (16, 6), mm)
    d.ellipse([16, 6, 111, 101], outline=(80, 40, 10, 255), width=3)
    d.ellipse([24, 14, 103, 93], outline=(255, 244, 200, 200), width=2)
    f = ImageFont.truetype(FONT, 52)
    d.text((64, 56), str(n), font=f, anchor='mm', fill=(255, 250, 235, 255), stroke_width=3, stroke_fill=(60, 26, 6, 255))
    md.save(A + f'rk/md{n}.webp', quality=92, method=6)
print('ok')
