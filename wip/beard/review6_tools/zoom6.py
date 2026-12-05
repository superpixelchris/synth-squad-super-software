#!/usr/bin/env python3
"""python3 zoom6.py OUT.png MAIN_DIR BRANCH_DIR name[:y0:y1:x0:x1] ...   6x main | branch | where they differ (red), one row per picture,
with a light grid every pixel, a darker one every 5, and the row/column numbers at the left/top. Without a box: the difference box, padded by 6."""
import sys, numpy as np
from PIL import Image, ImageDraw
S = int(__import__("os").environ.get("S", "6")); out, A, B = sys.argv[1:4]; rows = []
def load(p): return np.asarray(Image.open(p).convert('RGBA')).astype(np.int32)
def panel(img, box, mark=None):
    y0, y1, x0, x1 = box; c = img[y0:y1, x0:x1].copy(); h, w = c.shape[:2]
    bg = np.zeros((h, w, 3), int); chk = ((np.add.outer(np.arange(h), np.arange(w)) % 2) == 0); bg[:] = 200; bg[chk] = 225
    al = c[..., 3:4] / 255.0; rgb = (c[..., :3] * al + bg * (1 - al)).astype(np.uint8)
    if mark is not None: m = mark[y0:y1, x0:x1]; rgb[m] = (rgb[m] * 0.4 + np.array([255, 0, 0]) * 0.6).astype(np.uint8)
    im = Image.fromarray(rgb).resize((w * S, h * S), Image.NEAREST); d = ImageDraw.Draw(im)
    for i in range(w + 1): d.line([(i * S, 0), (i * S, h * S)], fill=(90, 90, 90) if (x0 + i) % 5 == 0 else (160, 160, 160))
    for j in range(h + 1): d.line([(0, j * S), (w * S, j * S)], fill=(90, 90, 90) if (y0 + j) % 5 == 0 else (160, 160, 160))
    return im
for arg in sys.argv[4:]:
    p = arg.split(':'); n = p[0]; a, b = load(A + '/' + n), load(B + '/' + n); dm = (a != b).any(2)
    if len(p) == 5: box = tuple(map(int, p[1:]))
    else:
        ys, xs = np.nonzero(dm) if dm.any() else (np.array([40]), np.array([40]))
        box = (max(0, ys.min() - 6), min(128, ys.max() + 7), max(0, xs.min() - 6), min(80, xs.max() + 7))
    ims = [panel(a, box), panel(b, box), panel(b, box, dm)]
    W = sum(i.width for i in ims) + 2 * 12 + 40; Hh = ims[0].height + 30; row = Image.new('RGB', (W, Hh), (255, 255, 255)); d = ImageDraw.Draw(row)
    d.text((2, 2), n + '  rows %d-%d cols %d-%d   main | branch | differ' % (box[0], box[1] - 1, box[2], box[3] - 1), fill=(0, 0, 0))
    x = 40
    for j in range(box[1] - box[0]):
        if (box[0] + j) % 5 == 0: d.text((2, 22 + j * S), str(box[0] + j), fill=(0, 0, 0))
    for im in ims:
        row.paste(im, (x, 22))
        for i in range(box[3] - box[2]):
            if (box[2] + i) % 5 == 0: d.text((x + i * S, 12), str(box[2] + i), fill=(0, 0, 160))
        x += im.width + 12
    rows.append(row)
W = max(r.width for r in rows); H = sum(r.height for r in rows); sheet = Image.new('RGB', (W, H), (255, 255, 255)); y = 0
for r in rows: sheet.paste(r, (0, y)); y += r.height
sheet.save(out); print(out, sheet.size)
