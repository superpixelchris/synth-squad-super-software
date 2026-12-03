# compose.py RENDERDIR OUTDIR : children_sheet.png (4x) and shoes.png (8x) from the renders of pic.js
import sys, os
from PIL import Image, ImageDraw, ImageFont
D, O = sys.argv[1], sys.argv[2]; os.makedirs(O, exist_ok=True)
F = lambda n: ImageFont.truetype('/usr/share/fonts/truetype/dejavu/DejaVuSans.ttf', n)
BG = (150, 150, 158)
def crop(name, box, k):
    im = Image.open(os.path.join(D, name + '.png')).convert('RGBA').crop(box); bg = Image.new('RGBA', im.size, BG + (255,)); bg.alpha_composite(im)
    return bg.resize((im.width * k, im.height * k), Image.NEAREST).convert('RGB')
VIEWS = [('q', '3/4 front'), ('f', 'front'), ('qb', '3/4 behind'), ('b', 'behind')]
# the children sheet: a row per outfit, a group of four views per size and build
SZ = [('child_regular', 'Child, regular'), ('child_thin', 'Child, thin'), ('small_regular', 'Small child, regular'), ('small_thin', 'Small child, thin'), ('teen_thin', 'Teen (short and thin)')]
OUTF = [('a_tee', 'Tee, jeans'), ('b_dress', 'Dress'), ('c_hood', 'Hoodie, baggy sleeves, joggers'), ('d_tank', 'Camisole, shorts'), ('e_skirt', 'Striped elbow sleeves, mini skirt')]
k = 4; box = (18, 22, 62, 120); cw, ch = (box[2] - box[0]) * k, (box[3] - box[1]) * k; gap = 24; left = 230; top = 90
W = left + len(SZ) * (4 * cw + gap); H = top + len(OUTF) * (ch + 10)
sh = Image.new('RGB', (W, H), BG); d = ImageDraw.Draw(sh)
d.text((10, 8), 'Children on the new body: every size and build, four views, five outfits (4x, one square = one pixel)', fill=(0, 0, 0), font=F(26))
for i, (sk, sl) in enumerate(SZ):
    x0 = left + i * (4 * cw + gap); d.text((x0, 44), sl, fill=(0, 0, 0), font=F(24))
    for j, (_, vl) in enumerate(VIEWS): d.text((x0 + j * cw + 4, 70), vl, fill=(30, 30, 30), font=F(15))
for r, (ok, ol) in enumerate(OUTF):
    y0 = top + r * (ch + 10); d.text((10, y0 + ch // 2 - 30), ol.replace(', ', ',\n'), fill=(0, 0, 0), font=F(20))
    for i, (sk, _) in enumerate(SZ):
        for j, (v, _) in enumerate(VIEWS): sh.paste(crop('c_%s__%s__%s' % (ok, sk, v), box, k), (left + i * (4 * cw + gap) + j * cw, y0))
sh.save(os.path.join(O, 'children_sheet.png')); print('children_sheet', sh.size)
# the shoes: the made child shoe (child, small child) beside an adult's original drawing, in the same colour, 8x
k = 8; rows = [('child', 'Child: generated shoe'), ('small', 'Small child: generated shoe'), ('regular', 'Adult: original shoe drawing (Sneakers), for reference')]
bx = (22, 104, 58, 119); cw, ch = (bx[2] - bx[0]) * k, (bx[3] - bx[1]) * k; left = 20; top = 60
W = left + 4 * (cw + 16); H = top + len(rows) * (ch + 60)
sh = Image.new('RGB', (W, H), BG); d = ImageDraw.Draw(sh)
d.text((10, 10), 'Child shoe in the chosen shoe colour (8x, one square = one pixel)', fill=(0, 0, 0), font=F(26))
for r, (s, lbl) in enumerate(rows):
    y0 = top + r * (ch + 60); d.text((left, y0), lbl, fill=(0, 0, 0), font=F(22))
    for j, (v, vl) in enumerate(VIEWS):
        x = left + j * (cw + 16); d.text((x, y0 + 28), vl, fill=(30, 30, 30), font=F(16)); sh.paste(crop('s_%s__%s' % (s, v), bx, k), (x, y0 + 50))
sh.save(os.path.join(O, 'shoes.png')); print('shoes', sh.size)
