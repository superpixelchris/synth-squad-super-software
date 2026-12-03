#!/usr/bin/env python3
"""python3 sheet5.py MAIN_DIR BRANCH_DIR OUT.png SCALE name[:label] ...   main | branch | difference, cropped round the head and neck, enlarged.
The difference column shows the branch with pixels the branch empties in magenta and pixels it adds or recolours in cyan."""
import sys, os, numpy as np
from PIL import Image, ImageDraw
A, B, OUT, S = sys.argv[1], sys.argv[2], sys.argv[3], int(sys.argv[4]); items = sys.argv[5:]
BG = (200, 200, 200, 255)
def load(p): return np.asarray(Image.open(p).convert('RGBA')).astype(np.uint8)
def flat(a):
    o = np.zeros_like(a); o[...] = BG; m = a[..., 3] > 127; o[m] = a[m]; o[..., 3] = 255; return o
rows = []
for it in items:
    n, _, lab = it.partition(':'); a, b = load(os.path.join(A, n)), load(os.path.join(B, n))
    dm = (a != b).any(2); opa, opb = a[..., 3] > 127, b[..., 3] > 127
    if dm.any(): ys, xs = np.nonzero(dm); y0, y1, x0, x1 = max(0, ys.min() - 12), min(128, ys.max() + 13), max(0, xs.min() - 14), min(80, xs.max() + 15)
    else: y0, y1, x0, x1 = 20, 70, 20, 60
    if y1 - y0 < 30: y1 = min(128, y0 + 30)
    d = flat(b).copy(); d[dm & opa & ~opb] = (255, 0, 255, 255); d[dm & opb] = (0, 220, 255, 255)
    tiles = [flat(a)[y0:y1, x0:x1], flat(b)[y0:y1, x0:x1], d[y0:y1, x0:x1]]
    im = Image.new('RGBA', (sum(t.shape[1] for t in tiles) * S + 4 * S, (y1 - y0) * S + 16), (255, 255, 255, 255)); dr = ImageDraw.Draw(im)
    x = 0
    for t in tiles:
        im.paste(Image.fromarray(t).resize((t.shape[1] * S, t.shape[0] * S), Image.NEAREST), (x, 16)); x += t.shape[1] * S + 2 * S
    dr.text((2, 2), (lab or n) + f'   rows {y0}-{y1 - 1}, cols {x0}-{x1 - 1}   main | branch | difference', fill=(0, 0, 0, 255))
    rows.append(im)
W = max(r.width for r in rows); H = sum(r.height for r in rows) + 4 * len(rows)
sh = Image.new('RGBA', (W, H), (255, 255, 255, 255)); y = 0
for r in rows: sh.paste(r, (0, y)); y += r.height + 4
sh.convert('RGB').save(OUT); print(OUT, sh.size)
