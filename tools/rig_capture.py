"""Captură pentru rig-ul de test (rig/stage.html) – NU atinge jocul.

Deschide rig/stage.html?anim=X&t=T&cap=1 (ceas virtual + seed fix => același cadru de fiecare dată),
ia N cadre pe secundă și scrie în rig/captures/<anim>/:
  <anim>_frames.png   planșa cu toate cadrele (numerotate, timpul sub fiecare)
  <anim>_bones.png    planșa de comparație: piese | oase (cu linia de sol)
  <anim>.gif          animația (360 px lățime)
  <anim>.mp4          animația (720 px lățime, H.264), repetată până la minim --min-sec secunde

Folosire (din rădăcina repo-ului):
  python tools/rig_capture.py attack --fps 30
  python tools/rig_capture.py idle walk attack --fps 30
Skill-urile lungi: <anim>_overview.png (rezumat) + <anim>_frames_pNN.png / <anim>_bones_pNN.png (câte --per-page cadre).
Opțiuni: --per-page N, --dur S (altă lungime), --wings off|small|fire|gold, --ground (linia de sol și pe planșa de cadre),
         --cols N, --thumb PX, --min-sec S, --keep-frames (păstrează PNG-urile cadrelor), --out DIR.
Lungimea implicită: idle 1,6 s și walk 0,72 s (un ciclu), mișcările până se termină în motor.
Cere: Python Playwright (aceeași versiune ca browserul), Pillow, ffmpeg (pentru MP4).
"""
import argparse, math, mimetypes, os, shutil, subprocess, sys, tempfile, time
from playwright.sync_api import sync_playwright
from PIL import Image, ImageDraw, ImageFont

ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
HOST = 'http://ea.test/'
VW, VH, DSF = 360, 560, 2            # stage 9:14 like the phone frame; frames are 720 x 1120 px
BG, PANEL, INK, MUTE, EMBER = (21, 18, 29), (31, 27, 41), (239, 230, 214), (169, 159, 182), (255, 138, 61)


def font(size, bold=False):
    for f in (('/usr/share/fonts/opentype/inter/Inter-SemiBold.otf' if bold else '/usr/share/fonts/opentype/inter/Inter-Regular.otf'),
              '/usr/share/fonts/truetype/dejavu/DejaVuSans-Bold.ttf' if bold else '/usr/share/fonts/truetype/dejavu/DejaVuSans.ttf'):
        if os.path.isfile(f):
            return ImageFont.truetype(f, size)
    return ImageFont.load_default()


def serve(route):
    path = route.request.url[len(HOST):].split('?')[0].split('#')[0]
    p = os.path.normpath(os.path.join(ROOT, path))
    if p.startswith(ROOT) and os.path.isfile(p):
        with open(p, 'rb') as fh:
            route.fulfill(body=fh.read(), content_type=mimetypes.guess_type(p)[0] or 'application/octet-stream')
    else:
        route.fulfill(status=404, body='')


class Stage:
    def __init__(self, pw, wings):
        self.br = pw.chromium.launch()
        self.ctx = self.br.new_context(viewport={'width': VW, 'height': VH}, device_scale_factor=DSF, service_workers='block')
        self.ctx.route(HOST + '**', serve)
        self.ctx.route(lambda u: u.startswith('http') and not u.startswith(HOST), lambda r: r.abort())   # offline: same fonts every run
        self.pg = self.ctx.new_page()
        self.errs = []
        self.pg.on('pageerror', lambda e: self.errs.append(str(e)[:300]))
        self.wings = wings

    def open(self, anim, t):
        url = f'{HOST}rig/stage.html?cap=1&anim={anim}&t={t:.6f}&bones=0&ground=0'
        if self.wings:
            url += '&wings=' + self.wings
        self.pg.goto(url, wait_until='load')
        self.pg.wait_for_function('window.RIG_CAP && window.RIG_CAP.ready', timeout=20000)
        err = self.pg.evaluate('RIG_CAP.error')
        if err or self.errs:
            raise SystemExit(f'Eroare în pagină ({anim}, t={t}): {err or self.errs}')

    def shot(self, path, bones, ground):
        self.pg.evaluate(f'RIG_CAP.show({{bones: {str(bones).lower()}, ground: {str(ground).lower()}}})')
        self.pg.screenshot(path=path)

    def close(self):
        self.br.close()


def sheet(cells, title, sub, cols, out):
    """cells: list of (list_of_images, number, time) – several images in one cell = side by side."""
    n = len(cells)
    cols = max(1, min(cols, n))
    rows = math.ceil(n / cols)
    iw, ih = cells[0][0][0].size
    k = len(cells[0][0])
    gap, pad, lab = 6, 18, 30
    cw, chh = iw * k + gap * (k - 1), ih + lab
    head = 74
    W, H = pad * 2 + cols * cw + (cols - 1) * 14, head + pad + rows * chh + (rows - 1) * 14 + pad
    S = Image.new('RGB', (W, H), BG)
    d = ImageDraw.Draw(S)
    d.text((pad, 14), title, font=font(30, True), fill=INK)
    d.text((pad, 50), sub, font=font(15), fill=MUTE)
    fN, fT = font(15, True), font(15)
    for i, (imgs, num, t) in enumerate(cells):
        r, c = divmod(i, cols)
        x, y = pad + c * (cw + 14), head + pad + r * (chh + 14)
        for j, im in enumerate(imgs):
            S.paste(im, (x + j * (iw + gap), y))
        d.rectangle([x - 1, y - 1, x + cw, y + ih], outline=(58, 51, 71))
        tag = f'{num:02d}'
        tw = d.textlength(tag, font=fN)
        d.rounded_rectangle([x + 4, y + 4, x + 14 + tw, y + 26], 5, fill=(10, 7, 16))
        d.text((x + 9, y + 6), tag, font=fN, fill=EMBER)
        txt = f't = {t:.3f} s'
        d.text((x + (cw - d.textlength(txt, font=fT)) / 2, y + ih + 6), txt, font=fT, fill=INK)
    S.save(out, optimize=True)
    return S.size


def capture(pw, anim, a):
    wings = a.wings
    st = Stage(pw, wings)
    try:
        st.open(anim, 0)
        label = st.pg.evaluate('RIG_CAP.label')
        dur = a.dur or st.pg.evaluate('RIG_CAP.measure()')
        is_loop = anim in ('idle', 'walk')
        n = round(dur * a.fps) if is_loop else int(math.floor(dur * a.fps + 1e-9)) + 1   # loops: end frame = first frame, skip it
        times = [i / a.fps for i in range(n)]
        out = os.path.join(a.out, anim)
        os.makedirs(out, exist_ok=True)
        tmp = tempfile.mkdtemp(prefix=f'rigcap_{anim}_')
        t0 = time.time()
        for i, t in enumerate(times):
            st.open(anim, t)
            st.shot(os.path.join(tmp, f'p{i:04d}.png'), False, a.ground)
            st.shot(os.path.join(tmp, f'b{i:04d}.png'), True, True)
        print(f'  {anim}: {n} cadre în {time.time() - t0:.1f} s', flush=True)
    finally:
        st.close()

    keep = .80                                   # sheets: crop the empty floor below the ground line (ground is at 74 %)
    crop = lambda im: im.crop((0, 0, im.width, round(im.height * keep)))
    tw, tw2 = a.thumb, round(a.thumb * 1.3)
    plain = [Image.open(os.path.join(tmp, f'p{i:04d}.png')).convert('RGB') for i in range(n)]
    bones = [Image.open(os.path.join(tmp, f'b{i:04d}.png')).convert('RGB') for i in range(n)]
    small = lambda im, w=tw: crop(im).resize((w, round(w * VH * keep / VW)), Image.LANCZOS)
    name = anim.upper()
    info = f'{n} cadre · {a.fps} fps · {dur:.2f} s · {label} · rig/stage.html?anim={anim}&t=…' + (f' · aripi {wings}' if wings else '')
    legend = ' · cyan = față, roz = spate, galben = coloană / cap, alb = sabie, verde = sol'
    for f in os.listdir(out):                    # old pages of this anim
        if f.startswith(f'{anim}_') and f.endswith('.png'):
            os.remove(os.path.join(out, f))
    cells_p = [([small(plain[i])], i + 1, t) for i, t in enumerate(times)]
    cells_b = [([small(plain[i], tw2), small(bones[i], tw2)], i + 1, t) for i, t in enumerate(times)]
    per, perb = max(1, a.per_page), max(1, a.per_page // 2)
    sizes = []
    if n <= per:                                 # short move: one sheet, like before
        sizes.append(sheet(cells_p, f'{name} – cadre', info, a.cols, os.path.join(out, f'{anim}_frames.png')))
    else:                                        # long skill: overview + readable pages
        step = math.ceil(n / per)
        ov = [cells_p[i] for i in range(0, n, step)]
        sizes.append(sheet(ov, f'{name} – rezumat (1 din {step})', info, a.cols, os.path.join(out, f'{anim}_overview.png')))
        pages = math.ceil(n / per)
        for k in range(pages):
            ch = cells_p[k * per:(k + 1) * per]
            sizes.append(sheet(ch, f'{name} – cadre {ch[0][1]}–{ch[-1][1]} (pagina {k + 1}/{pages})', info, a.cols,
                               os.path.join(out, f'{anim}_frames_p{k + 1:02d}.png')))
    if n <= perb:
        sizes.append(sheet(cells_b, f'{name} – piese | oase', info + legend, max(1, a.cols // 2), os.path.join(out, f'{anim}_bones.png')))
    else:
        pages = math.ceil(n / perb)
        for k in range(pages):
            ch = cells_b[k * perb:(k + 1) * perb]
            sizes.append(sheet(ch, f'{name} – piese | oase {ch[0][1]}–{ch[-1][1]} (pagina {k + 1}/{pages})', info + legend,
                               max(1, a.cols // 2), os.path.join(out, f'{anim}_bones_p{k + 1:02d}.png')))

    # GIF (360 px, adaptive palette per frame)
    gw = VW
    g = [im.resize((gw, round(gw * VH / VW)), Image.LANCZOS) for im in plain]
    ms = round(1000 / a.fps)
    g[0].save(os.path.join(out, f'{anim}.gif'), save_all=True, append_images=g[1:], duration=ms, loop=0, optimize=True, disposal=1)

    # MP4 (full 720 px frames), repeated to at least --min-sec
    reps = max(1, math.ceil(a.min_sec / (n / a.fps)))
    lst = os.path.join(tmp, 'list.txt')
    with open(lst, 'w') as fh:
        for _ in range(reps):
            for i in range(n):
                fh.write(f"file 'p{i:04d}.png'\nduration {1 / a.fps:.6f}\n")
        fh.write(f"file 'p{n - 1:04d}.png'\n")
    ff = shutil.which('ffmpeg')
    mp4 = os.path.join(out, f'{anim}.mp4')
    if ff:
        subprocess.run([ff, '-y', '-loglevel', 'error', '-f', 'concat', '-safe', '0', '-i', lst, '-r', str(a.fps), '-c:v', 'libx264',
                        '-pix_fmt', 'yuv420p', '-crf', '18', '-movflags', '+faststart', mp4], check=True, cwd=tmp)
    else:
        print('  ! ffmpeg lipsește: MP4 nu a fost făcut')

    if a.keep_frames:
        fr = os.path.join(out, 'frames')
        shutil.rmtree(fr, ignore_errors=True)
        shutil.copytree(tmp, fr, ignore=shutil.ignore_patterns('list.txt'))
    shutil.rmtree(tmp, ignore_errors=True)
    for f in sorted(os.listdir(out)):
        p = os.path.join(out, f)
        if os.path.isfile(p):
            print(f'    {os.path.relpath(p, ROOT)}  {os.path.getsize(p) / 1024:.0f} KB')
    print(f'    {len(sizes)} planșe (max {max(w for w, h in sizes)}x{max(h for w, h in sizes)} px); MP4 ×{reps}')


def main():
    ap = argparse.ArgumentParser(description='Captură cadre pentru rig/stage.html (planșe PNG, comparație oase, GIF, MP4).')
    ap.add_argument('anims', nargs='+', help='idle, walk, attack, dragonfire, inferno, phoenix')
    ap.add_argument('--fps', type=float, default=30)
    ap.add_argument('--dur', type=float, default=None, help='lungimea în secunde (implicit: din motor)')
    ap.add_argument('--wings', choices=['off', 'small', 'fire', 'gold'], default=None)
    ap.add_argument('--ground', action='store_true', help='linia de sol și pe planșa de cadre')
    ap.add_argument('--cols', type=int, default=6, help='cadre pe rând (planșa de oase: jumătate)')
    ap.add_argument('--thumb', type=int, default=280, help='lățimea unui cadru pe planșă (px)')
    ap.add_argument('--per-page', type=int, default=24, help='cadre pe o pagină de planșă (skill-urile lungi se împart în pagini + rezumat)')
    ap.add_argument('--min-sec', type=float, default=3, help='MP4: repetă animația până la minim atâtea secunde')
    ap.add_argument('--keep-frames', action='store_true')
    ap.add_argument('--out', default=os.path.join(ROOT, 'rig', 'captures'))
    a = ap.parse_args()
    if a.fps <= 0 or a.fps > 240:
        sys.exit('--fps trebuie între 1 și 240')
    if a.fps == int(a.fps):
        a.fps = int(a.fps)
    with sync_playwright() as pw:
        for anim in a.anims:
            capture(pw, anim.lower(), a)


if __name__ == '__main__':
    main()
