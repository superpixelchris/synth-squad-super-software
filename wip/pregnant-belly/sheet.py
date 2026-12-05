# Puts the tiles made by render.js into one sheet.
#   python3 sheet.py out.png "label=dir[:rig2]" "label=dir[:rig2]" ... [--outfits bare,tee,dress,jacket] [--z 6]
# rows: outfit x height; columns: view x the builds given (in that order).
import sys, os
from PIL import Image, ImageDraw, ImageFont
a = sys.argv[1:]; out = a.pop(0); Z = 6; outfits = ['bare', 'tee', 'dress', 'jacket']
cols = []
while a:
    x = a.pop(0)
    if x == '--outfits': outfits = a.pop(0).split(','); continue
    if x == '--z': Z = int(a.pop(0)); continue
    lab, d = x.split('='); r = '1'
    if ':' in d: d, r = d.rsplit(':', 1)
    cols.append((lab, d, r))
NAMES = {'bare': 'Bare', 'tee': 'Tee', 'dress': 'Dress', 'jacket': 'Trousers + jacket', 'suit': 'Trousers + suit jacket', 'skirt': 'Tee + skirt', 'long': 'Pullover'}
VIEWS = [('q', '3/4 front'), ('f', 'Front'), ('qb', '3/4 behind'), ('b', 'Behind')]
X0, X1, Y0, Y1 = 14, 68, 24, 120                      # the crop of each 80x128 tile (the figure with a margin)
tw, th = (X1 - X0) * Z, (Y1 - Y0) * Z
f1 = ImageFont.truetype('/usr/share/fonts/truetype/dejavu/DejaVuSans-Bold.ttf', 22); f2 = ImageFont.truetype('/usr/share/fonts/truetype/dejavu/DejaVuSans.ttf', 18)
LW, TH = 210, 70; BG = (207, 214, 223, 255); INK = (34, 34, 51)
rows = [(o, h) for o in outfits for h in ('regular', 'short')]
gw = len(cols) * tw + 16
S = Image.new('RGBA', (LW + len(VIEWS) * gw, TH + len(rows) * (th + 8)), BG); d = ImageDraw.Draw(S)
for i, (k, vn) in enumerate(VIEWS):
    d.text((LW + i * gw + 6, 8), vn, fill=INK, font=f1)
    for j, (lab, _, _) in enumerate(cols): d.text((LW + i * gw + j * tw + 6, 40), lab, fill=INK, font=f2)
for r, (o, h) in enumerate(rows):
    y = TH + r * (th + 8); d.text((8, y + 20), NAMES.get(o, o), fill=INK, font=f1); d.text((8, y + 50), h.capitalize(), fill=INK, font=f2)
    for i, (k, vn) in enumerate(VIEWS):
        for j, (lab, dr, rg) in enumerate(cols):
            p = os.path.join(dr, 't_%s_%s_%s_%s.png' % (o, h, k, rg))
            if not os.path.exists(p): continue
            im = Image.open(p).convert('RGBA').crop((X0, Y0, X1, Y1)).resize((tw, th), Image.NEAREST)
            S.alpha_composite(im, (LW + i * gw + j * tw, y))
S.save(out); print(out, S.size)
