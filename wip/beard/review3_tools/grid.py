# grid.py OUT.png SCALE COLS DIRA DIRB name... : compact grid of main|branch pairs cropped to the changed rows (+-12), with a tiny label
import sys, os, numpy as np
from PIL import Image, ImageDraw
out, S, C, DA, DB = sys.argv[1], int(sys.argv[2]), int(sys.argv[3]), sys.argv[4], sys.argv[5]; names = sys.argv[6:]
def comp(img):
    al = img[..., 3:4] / 255.0; o = np.zeros(img.shape[:2] + (3,)); o[:] = 150; return (img[..., :3] * al + o * (1 - al)).astype(np.uint8)
tiles = []
for n in names:
    a = np.asarray(Image.open(f'{DA}/{n}').convert('RGBA')).astype(int); b = np.asarray(Image.open(f'{DB}/{n}').convert('RGBA')).astype(int)
    d = (a != b).any(2); ys = np.nonzero(d)[0]
    y0, y1 = (max(0, ys.min() - 12), min(128, ys.max() + 8)) if len(ys) else (20, 60)
    y1 = max(y1, y0 + 30)
    xs = np.nonzero((a[...,3]>0).any(0)|(b[...,3]>0).any(0))[0]; xa, xb = max(0, xs.min()-1), min(80, xs.max()+2); dx = np.nonzero(d.any(0))[0]
    if len(dx): xa, xb = max(0, dx.min()-14), min(80, dx.max()+15)
    A = comp(a)[y0:y1, xa:xb]; B = comp(b)[y0:y1, xa:xb]
    row = np.concatenate([A, np.full((y1 - y0, 1, 3), 255, np.uint8), B], 1)
    im = Image.fromarray(row).resize((row.shape[1] * S, row.shape[0] * S), Image.NEAREST)
    can = Image.new('RGB', (im.width, im.height + 11), (255, 255, 255)); can.paste(im, (0, 11)); ImageDraw.Draw(can).text((1, 0), n[:60] + f' r{y0}', fill=(0, 0, 0))
    tiles.append(can)
TW = max(t.width for t in tiles); rows = [tiles[i:i + C] for i in range(0, len(tiles), C)]
H = sum(max(t.height for t in r) + 3 for r in rows)
sheet = Image.new('RGB', (TW * C + 3 * C, H), (255, 255, 255)); y = 0
for r in rows:
    for i, t in enumerate(r): sheet.paste(t, (i * (TW + 3), y))
    y += max(t.height for t in r) + 3
sheet.save(out)
