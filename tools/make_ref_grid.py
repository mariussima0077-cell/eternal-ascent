# Referință generică pentru o planșă ChatGPT: grilă cols x rows, fond verde/negru, etichete „#ID · n NUME” în fiecare celulă.
# Folosire: python3 tools/make_ref_grid.py OUT.png "#SE1 SET EMBLEMS" 1536 1024 4 2 green "1 WARLORD" "2 BOG KING" ...
import sys
from PIL import Image, ImageDraw, ImageFont
out, title, W, H, cols, rows, bg = sys.argv[1], sys.argv[2], int(sys.argv[3]), int(sys.argv[4]), int(sys.argv[5]), int(sys.argv[6]), sys.argv[7]
labels = sys.argv[8:]
F = '/usr/share/fonts/truetype/dejavu/DejaVuSans-Bold.ttf'
col = (0, 255, 0) if bg == 'green' else (0, 0, 0)
fg = (0, 0, 0) if bg == 'green' else (255, 255, 255)
im = Image.new('RGB', (W, H), col); d = ImageDraw.Draw(im)
cw, ch = W // cols, H // rows
ft = ImageFont.truetype(F, 26); fl = ImageFont.truetype(F, max(16, min(30, cw // 13)))
for i in range(cols * rows):
    x, y = (i % cols) * cw, (i // cols) * ch
    for k in range(0, cw, 12): d.line([x + k, y, x + k + 6, y], fill=(0, 140, 0) if bg == 'green' else (70, 70, 70), width=2)
    for k in range(0, ch, 12): d.line([x, y + k, x, y + k + 6], fill=(0, 140, 0) if bg == 'green' else (70, 70, 70), width=2)
    lab = f"{title.split()[0]} · {labels[i]}" if i < len(labels) else f"{title.split()[0]} · —"
    tw = d.textlength(lab, font=fl); d.text((x + (cw - tw) / 2, y + ch - 58), lab, font=fl, fill=fg)
d.text((12, 8), f"{title} – reference ({W}x{H}, {cols}x{rows} cells {cw}x{ch})", font=ft, fill=fg)
im.save(out); print(out)
