#!/usr/bin/env python3
"""Cast sheet: python3 sheet.py RENDER_DIR OUT_DIR
One row per cast member; for each view (3/4 front, front, 3/4 behind, behind) three columns: original | today's body | new body, at 6x.
Writes OUT_DIR/cast_vs_originals.png and OUT_DIR/cast_<Name>.png.  Renders: cast_<Name>_<o|n>_<q|f|qb|b>.png from cast.js.
"""
import sys, os, numpy as np
from PIL import Image, ImageDraw, ImageFont
HERE = os.path.dirname(os.path.abspath(__file__)); REPO = os.path.abspath(os.path.join(HERE, '..', '..', '..'))
ORIG = os.path.join(REPO, 'cast_originals_2026-11-30', 'pictures')
CAST = ['Frank', 'Roddy', 'Lauren', 'Darrick', 'Sophia', 'Charles', 'Timi']
VIEWS = [('q', '3/4 front'), ('f', 'front'), ('qb', '3/4 behind'), ('b', 'behind')]
S = 6; TW, TH = 80 * S, 128 * S; GAP, VGAP, LBL, NAMEW = 6, 30, 70, 0
BG = (200, 200, 205); VBG = (255, 255, 255)
def font(sz):
    for p in ('/usr/share/fonts/truetype/dejavu/DejaVuSans-Bold.ttf', '/usr/share/fonts/truetype/dejavu/DejaVuSans.ttf'):
        if os.path.exists(p): return ImageFont.truetype(p, sz)
    return ImageFont.load_default()
F1, F2 = font(30), font(24)
def tiles(rd, n):
    o = Image.open(os.path.join(ORIG, n + '_4views_1x.png')).convert('RGBA'); r = []
    for i, (k, _) in enumerate(VIEWS):
        r.append([o.crop((i * 80, 0, i * 80 + 80, 128)),
                  Image.open(os.path.join(rd, 'cast_%s_o_%s.png' % (n, k))).convert('RGBA'),
                  Image.open(os.path.join(rd, 'cast_%s_n_%s.png' % (n, k))).convert('RGBA')])
    return r
def row_img(rd, n, header=True):
    W = 4 * (3 * TW + 2 * GAP) + 3 * VGAP; H = TH + (LBL * 2 if header else LBL)
    im = Image.new('RGB', (W, H), VBG); d = ImageDraw.Draw(im); y0 = H - TH
    for i, (trip, (_, vn)) in enumerate(zip(tiles(rd, n), VIEWS)):
        x0 = i * (3 * TW + 2 * GAP + VGAP)
        if header: d.text((x0 + 4, 8), vn, fill=(0, 0, 0), font=F1)
        for j, (t, lab) in enumerate(zip(trip, ('original', "today's body", 'new body'))):
            x = x0 + j * (TW + GAP); bg = Image.new('RGBA', (TW, TH), BG + (255,))
            bg.alpha_composite(t.resize((TW, TH), Image.NEAREST)); im.paste(bg.convert('RGB'), (x, y0))
            d.text((x + 4, y0 - 34), (n + ': ' if j == 0 else '') + lab, fill=(0, 0, 0), font=F2)
    return im
def main():
    rd, od = sys.argv[1], sys.argv[2]; os.makedirs(od, exist_ok=True); rows = []
    for n in CAST:
        r = row_img(rd, n); r.save(os.path.join(od, 'cast_%s.png' % n), optimize=True); rows.append(r)
    W = rows[0].width; H = sum(r.height for r in rows) + 20 * (len(rows) - 1)
    big = Image.new('RGB', (W, H), VBG); y = 0
    for r in rows: big.paste(r, (0, y)); y += r.height + 20
    big.save(os.path.join(od, 'cast_vs_originals.png'), optimize=True); print(big.size)
if __name__ == "__main__": main()
