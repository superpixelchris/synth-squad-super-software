#!/usr/bin/env python3
"""Random-look sheets: python3 rsheet.py RENDER_DIR OUT.png [S] [pair]
Default: the 20 looks on the new body, 4 views each (3/4 front, front, 3/4 behind, behind), 5 looks per row, figure crop, at S x (default 3).
'pair': one strip per look, today's body 4 views | new body 4 views, written as OUT with _<i> before .png (for inspection)."""
import sys, os
from PIL import Image, ImageDraw
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from sheet import font
from zoom import comp
import numpy as np
V = ['q', 'f', 'qb', 'b']; BOX = (12, 0, 68, 124)
def tile(rd, i, t, k, S):
    a = np.asarray(Image.open(os.path.join(rd, 'rn_%d_%s_%s.png' % (i, t, k))).convert('RGBA')); x0, y0, x1, y1 = BOX
    return comp(a[y0:y1, x0:x1]).resize(((x1 - x0) * S, (y1 - y0) * S), Image.NEAREST).convert('RGB')
def main():
    rd, out = sys.argv[1], sys.argv[2]; S = int(sys.argv[3]) if len(sys.argv) > 3 else 3; pair = len(sys.argv) > 4
    tw, th = (BOX[2] - BOX[0]) * S, (BOX[3] - BOX[1]) * S; F = font(max(14, 6 * S))
    if pair:
        for i in range(20):
            im = Image.new('RGB', (8 * tw + 9 * 6, th + 40), (255, 255, 255)); d = ImageDraw.Draw(im)
            for j, t in enumerate('on'):
                for m, k in enumerate(V): im.paste(tile(rd, i, t, k, S), (j * (4 * tw + 30) + m * (tw + 4), 40))
                d.text((j * (4 * tw + 30), 4), 'look %d: %s' % (i, "today's body" if t == 'o' else 'new body'), fill=(0, 0, 0), font=F)
            im.save(out.replace('.png', '_%d.png' % i))
        return
    per = 5; gw = 4 * tw + 3 * 3; W = per * gw + (per - 1) * 24; rows = 4; H = rows * (th + 34) + 50
    im = Image.new('RGB', (W, H), (255, 255, 255)); d = ImageDraw.Draw(im)
    d.text((4, 4), '20 random looks, new body (each: 3/4 front, front, 3/4 behind, behind)', fill=(0, 0, 0), font=F)
    for i in range(20):
        r, c = divmod(i, per); x0, y0 = c * (gw + 24), 50 + r * (th + 34)
        d.text((x0, y0), 'look %d' % i, fill=(0, 0, 0), font=F)
        for m, k in enumerate(V): im.paste(tile(rd, i, 'n', k, S), (x0 + m * (tw + 3), y0 + 30))
    im.save(out, optimize=True); print(im.size)
if __name__ == '__main__': main()
