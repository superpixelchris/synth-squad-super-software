#!/usr/bin/env python3
"""python3 crop6.py OUT.png Y0 Y1 X0 X1 SCALE NAME DIR [DIR ...]: one crop per picture NAME from each DIR, side by side, enlarged, grid every pixel, background magenta"""
import sys
from PIL import Image, ImageDraw
out, y0, y1, x0, x1, s = sys.argv[1], *map(int, sys.argv[2:7]); names = sys.argv[7].split(','); dirs = sys.argv[8:]
w, h = (x1 - x0) * s, (y1 - y0) * s; W = Image.new('RGB', (len(dirs) * (w + 6), len(names) * (h + 6)), (255, 255, 255))
for j, n in enumerate(names):
    for i, d in enumerate(dirs):
        im = Image.open(f'{d}/{n}').convert('RGBA').crop((x0, y0, x1, y1)); bg = Image.new('RGBA', im.size, (255, 0, 255, 255)); bg.alpha_composite(im)
        z = bg.convert('RGB').resize((w, h), Image.NEAREST); g = ImageDraw.Draw(z)
        for k in range(0, w, s): g.line([(k, 0), (k, h)], fill=(90, 90, 90))
        for k in range(0, h, s): g.line([(0, k), (w, k)], fill=(90, 90, 90))
        W.paste(z, (i * (w + 6), j * (h + 6)))
W.save(out)
