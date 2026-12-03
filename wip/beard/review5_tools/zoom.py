#!/usr/bin/env python3
"""python3 zoom.py MAIN_DIR BRANCH_DIR OUT.png SCALE name@y0,y1,x0,x1 ...   main | branch at SCALE, with a pixel grid and row/col ticks"""
import sys, os, numpy as np
from PIL import Image, ImageDraw
A, B, OUT, S = sys.argv[1], sys.argv[2], sys.argv[3], int(sys.argv[4]); rows = []
for it in sys.argv[5:]:
    n, _, c = it.partition('@'); y0, y1, x0, x1 = map(int, c.split(','))
    tiles = []
    for D in (A, B):
        a = np.asarray(Image.open(os.path.join(D, n)).convert('RGBA')).copy(); m = a[..., 3] <= 127; a[m] = (200, 200, 200, 255); a[..., 3] = 255
        t = Image.fromarray(a[y0:y1, x0:x1]).resize(((x1 - x0) * S, (y1 - y0) * S), Image.NEAREST); d = ImageDraw.Draw(t)
        for k in range(x1 - x0): d.line([(k * S, 0), (k * S, t.height)], fill=(150, 150, 150) if (x0 + k) % 5 else (60, 60, 200))
        for k in range(y1 - y0): d.line([(0, k * S), (t.width, k * S)], fill=(150, 150, 150) if (y0 + k) % 5 else (60, 60, 200))
        tiles.append(t)
    im = Image.new('RGB', (tiles[0].width * 2 + 12, tiles[0].height + 16), (255, 255, 255)); im.paste(tiles[0], (0, 16)); im.paste(tiles[1], (tiles[0].width + 12, 16))
    ImageDraw.Draw(im).text((2, 2), f'{n}  rows {y0}-{y1-1} cols {x0}-{x1-1} (blue grid lines at multiples of 5)  main | branch', fill=(0, 0, 0)); rows.append(im)
W = max(r.width for r in rows); sh = Image.new('RGB', (W, sum(r.height + 4 for r in rows)), (255, 255, 255)); y = 0
for r in rows: sh.paste(r, (0, y)); y += r.height + 4
sh.save(OUT); print(OUT, sh.size)
