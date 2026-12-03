# compose.py IDDIR HRDIR OUT : nape.png. Each tile: before | after, at 5x, cropped round the nape. Rows: cast at Short (new body, today's body), a Teen, hairstyles.
import sys, os
from PIL import Image, ImageDraw, ImageFont
ID, HR, OUT = sys.argv[1:4]
SC = 5; X0, X1, Y0, Y1 = 20, 60, 22, 62          # crop (puppet pixels): head and collar of a Short figure
W, H = (X1 - X0) * SC, (Y1 - Y0) * SC
try: F = ImageFont.truetype('/usr/share/fonts/truetype/dejavu/DejaVuSans.ttf', 18); FS = ImageFont.truetype('/usr/share/fonts/truetype/dejavu/DejaVuSans.ttf', 15)
except Exception: F = FS = ImageFont.load_default()
def tile(path):
    im = Image.open(path).convert('RGBA').crop((X0, Y0, X1, Y1)).resize((W, H), Image.NEAREST)
    bg = Image.new('RGBA', im.size, (236, 236, 236, 255)); bg.alpha_composite(im); return bg
rows = []
CAST = ['Frank', 'Roddy', 'Lauren', 'Darrick', 'Sophia', 'Charles', 'Timi']
for body, lab in [('new', 'new body'), ('today', "today's body")]:
    rows.append(('Cast, Short, ' + lab, [(n, f'{ID}/M_cast_{n}_{body}_short_rest_{{v}}.png', f'{ID}/P_cast_{n}_{body}_short_rest_{{v}}.png') for n in CAST]))
HS = [('h41', 'long'), ('h44', 'long 2'), ('h20', 'short'), ('h09', 'curly'), ('h00', 'afro'), ('h19', 'buns'), ('h12', 'updo'), ('h17', 'ponytail'), ('h35', 'feathered'), ('h10', 'bob'), ('hijab', 'hijab'), ('bald', 'bald')]
for body, lab in [('new', 'new body'), ('today', "today's body")]:
    rows.append(('Teen, ' + lab + ', hairstyles', [(nm, f'{HR}/A_{h}_{body}_teen_{{v}}.png', f'{HR}/G_{h}_{body}_teen_{{v}}.png') for h, nm in HS[:6]]))
    rows.append(('Short, ' + lab + ', hairstyles', [(nm, f'{HR}/A_{h}_{body}_short_{{v}}.png', f'{HR}/G_{h}_{body}_short_{{v}}.png') for h, nm in HS]))
PAD, LAB = 10, 26
cellW = 2 * W + 4; per = 7
blocks = []
for title, items in rows:
    for v, vl in [('b', 'behind'), ('qb', '3/4 behind')]:
        for i in range(0, len(items), per): blocks.append((f'{title}, {vl}', items[i:i + per], v))
tw = per * (cellW + PAD) + PAD; th = sum(LAB + 20 + H + PAD for _ in blocks) + 40
S = Image.new('RGBA', (tw, th), (255, 255, 255, 255)); d = ImageDraw.Draw(S)
d.text((PAD, 8), 'Nape band fix: each pair is  before | after  (5x)', fill=(0, 0, 0), font=F); y = 40
for title, items, v in blocks:
    d.text((PAD, y), title, fill=(0, 0, 0), font=F); y += LAB
    for j, (nm, a, b) in enumerate(items):
        x = PAD + j * (cellW + PAD); d.text((x, y), nm + ':  before | after', fill=(60, 60, 60), font=FS)
        S.alpha_composite(tile(a.format(v=v)), (x, y + 20)); S.alpha_composite(tile(b.format(v=v)), (x + W + 4, y + 20))
    y += 20 + H + PAD
S.convert('RGB').save(OUT); print(OUT, S.size)
