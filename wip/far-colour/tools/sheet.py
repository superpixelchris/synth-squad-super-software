#!/usr/bin/env python3
"""The before-and-after picture: python3 sheet.py BEFORE_DIR NOW_DIR SWATCH.json OUT.png
Rows: Darrick, Sophia, Roddy, Lauren, Timi on the new body. For 3/4 front and 3/4 behind: original | 5g | now, at 6x (body crop, rows 34-124).
Below: swatches of sample colours with their far-side step, colour | 5g | now."""
import sys, os, json, numpy as np
from PIL import Image, ImageDraw, ImageFont
REPO = os.path.abspath(os.path.join(os.path.dirname(os.path.abspath(__file__)), '..', '..', '..')); ORIG = os.path.join(REPO, 'cast_originals_2026-11-30', 'pictures')
bd, nd, sj, out = sys.argv[1:5]; Z = 6; X0, X1, Y0, Y1 = 12, 68, 34, 124; CW, CH = (X1 - X0) * Z, (Y1 - Y0) * Z; BG = (150, 150, 150); PAD = 12; LAB = 30; NAMEW = 110
def font(s):
    for p in ('/usr/share/fonts/truetype/dejavu/DejaVuSans-Bold.ttf', '/usr/share/fonts/truetype/liberation/LiberationSans-Bold.ttf'):
        if os.path.exists(p): return ImageFont.truetype(p, s)
    return ImageFont.load_default()
F, FS, FT = font(20), font(15), font(12)
def cell(im): c = Image.new('RGBA', (80, 128), BG + (255,)); c.alpha_composite(im); return c.crop((X0, Y0, X1, Y1)).resize((CW, CH), Image.NEAREST)
names = ['Darrick', 'Sophia', 'Roddy', 'Lauren', 'Timi']; sw = json.load(open(sj))['sw']
W = NAMEW + 6 * (CW + PAD) + PAD + 24; SWH = 60; H = 2 * LAB + len(names) * (CH + PAD) + 60 + len(sw) * (SWH + 44) + 30
S = Image.new('RGB', (W, H), (40, 40, 44)); D = ImageDraw.Draw(S)
for j, v in enumerate(['3/4 front', '3/4 behind']):
    gx = NAMEW + j * (3 * (CW + PAD) + 24); D.text((gx + 1.5 * CW, 4), v, font=F, fill=(255, 255, 255), anchor='ma')
    for i, t in enumerate(['original', '5g', 'now']): D.text((gx + i * (CW + PAD) + CW / 2, LAB + 4), t, font=FS, fill=(220, 220, 220), anchor='ma')
for r, n in enumerate(names):
    y = 2 * LAB + r * (CH + PAD); D.text((8, y + CH / 2), n, font=F, fill=(255, 255, 255), anchor='lm'); og = Image.open(os.path.join(ORIG, n + '_4views_1x.png')).convert('RGBA')
    for j, (oi, k) in enumerate(((0, 'q'), (2, 'qb'))):
        gx = NAMEW + j * (3 * (CW + PAD) + 24)
        ims = [og.crop((oi * 80, 0, oi * 80 + 80, 128)), Image.open(os.path.join(bd, 'cast', 'cast_%s_n_%s.png' % (n, k))).convert('RGBA'), Image.open(os.path.join(nd, 'cast', 'cast_%s_n_%s.png' % (n, k))).convert('RGBA')]
        for i, im in enumerate(ims): S.paste(cell(im).convert('RGB'), (gx + i * (CW + PAD), y))
y = 2 * LAB + len(names) * (CH + PAD) + 14
D.text((8, y), "Far-side step on sample colours: each group of three is  colour | 5g | now", font=F, fill=(255, 255, 255)); y += 40
TITLE = {'near-black': 'Near-blacks (third is an exact neutral: keeps the cool shade)', 'near-white': 'Near-whites (third is pure white: keeps the cool shade)', 'grey': 'Greys, from exact neutral to faintly coloured', 'saturated': 'Strong colours (unchanged)'}
for g, cs in sw:
    D.text((8, y), TITLE.get(g, g), font=FS, fill=(220, 220, 220)); y += 24; x = 8; q = (W - 16 - 5 * 18) // 6 // 3
    for c in cs:
        for i, col in enumerate((c['c'], c['before'], c['now'])):
            D.rectangle((x + i * q, y, x + (i + 1) * q - 1, y + SWH - 1), fill=tuple(col))
            D.text((x + i * q + q / 2, y + SWH + 2), '%d,%d,%d' % tuple(col), font=FT, fill=(200, 200, 200), anchor='ma')
        x += 3 * q + 18
    y += SWH + 30
S.save(out); print(out, S.size)
