#!/usr/bin/env python3
"""python3 sheet4.py OUT.png SCALE A_DIR B_DIR name[:y0-y1] ...  -> rows of main | branch | difference (red), cropped to the rows (default: diff rows +-8), labelled"""
import sys, os, numpy as np
from PIL import Image, ImageDraw
out, S, A, B = sys.argv[1], int(sys.argv[2]), sys.argv[3], sys.argv[4]
BG = (236, 222, 255)  # a pale violet no garment uses, so slits of background read clearly
rows = []
for spec in sys.argv[5:]:
    n, _, rg = spec.partition(':')
    a = np.asarray(Image.open(os.path.join(A, n)).convert('RGBA')); b = np.asarray(Image.open(os.path.join(B, n)).convert('RGBA'))
    dm = (a.astype(int) != b.astype(int)).any(2)
    if rg: y0, y1 = map(int, rg.split('-'))
    else:
        ys = np.nonzero(dm.any(1))[0]; y0, y1 = (max(0, ys.min()-8), min(127, ys.max()+8)) if len(ys) else (20, 60)
    op = (a[..., 3] > 0) | (b[..., 3] > 0); xs = np.nonzero(op[y0:y1+1].any(0))[0]; x0, x1 = max(0, xs.min()-2), min(79, xs.max()+2)
    def comp(im):
        bg = Image.new('RGBA', (80, 128), BG + (255,)); bg.alpha_composite(Image.fromarray(im)); return bg.crop((x0, y0, x1+1, y1+1))
    d = b.copy(); d[..., 3] = (d[..., 3] * 0.35).astype(np.uint8); d[dm] = (255, 0, 0, 255)
    tiles = [comp(a), comp(b), comp(d)]
    rows.append((n + '  rows %d-%d' % (y0, y1), [t.resize((t.width*S, t.height*S), Image.NEAREST) for t in tiles]))
W = max(sum(t.width for t in ts) + 20*len(ts) for _, ts in rows) + 10; H = sum(ts[0].height + 22 for _, ts in rows) + 24
sh = Image.new('RGB', (W, H), (255, 255, 255)); dr = ImageDraw.Draw(sh); dr.text((10, 4), 'main | branch | difference (red)', fill=(0, 0, 0)); y = 22
for lab, ts in rows:
    dr.text((10, y), lab, fill=(0, 0, 0)); x = 10
    for t in ts: sh.paste(t, (x, y + 14)); x += t.width + 20
    y += ts[0].height + 22
sh.save(out)
