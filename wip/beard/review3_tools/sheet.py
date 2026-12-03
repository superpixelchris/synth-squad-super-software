# sheet.py OUT.png SCALE name1 name2 ... : rows of main | branch | difference (red), cropped around the head and neck, on grey
import sys, os, numpy as np
from PIL import Image, ImageDraw
R = os.path.dirname(os.path.abspath(__file__)) + '/..'
out, S = sys.argv[1], int(sys.argv[2]); names = sys.argv[3:]
crop = lambda a: a
tiles = []
for n in names:
    a = np.asarray(Image.open(f'{R}/main/{n}').convert('RGBA')).astype(int); b = np.asarray(Image.open(f'{R}/br/{n}').convert('RGBA')).astype(int)
    d = (a != b).any(2); ys, xs = np.nonzero(d | (a[..., 3] > 0))
    dy = np.nonzero(d)[0]
    if len(dy): y0 = max(0, dy.min() - 22); y1 = min(128, dy.max() + 14)
    else: y0, y1 = 10, 70
    al = np.nonzero((a[..., 3] > 0).any(0) | (b[..., 3] > 0).any(0))[0]; x0 = max(0, al.min() - 2); x1 = min(80, al.max() + 3)
    def comp(img):
        bg = np.zeros_like(img); bg[..., :3] = 150; bg[..., 3] = 255
        al = img[..., 3:4] / 255.0; o = bg.copy(); o[..., :3] = (img[..., :3] * al + bg[..., :3] * (1 - al)).astype(int); return o
    A = comp(a)[y0:y1, x0:x1]; B = comp(b)[y0:y1, x0:x1]; D = B.copy(); D[d[y0:y1, x0:x1]] = [255, 0, 0, 255]
    row = np.concatenate([A, np.full((y1 - y0, 1, 4), 255), B, np.full((y1 - y0, 1, 4), 255), D], 1).astype(np.uint8)
    im = Image.fromarray(row).resize((row.shape[1] * S, row.shape[0] * S), Image.NEAREST)
    can = Image.new('RGBA', (im.width, im.height + 14), (255, 255, 255, 255)); can.paste(im, (0, 14)); ImageDraw.Draw(can).text((2, 1), f'{n}  rows {y0}-{y1}  (main | branch | diff)', fill=(0, 0, 0, 255))
    tiles.append(can)
W = max(t.width for t in tiles); H = sum(t.height + 4 for t in tiles)
sheet = Image.new('RGBA', (W, H), (255, 255, 255, 255)); y = 0
for t in tiles: sheet.paste(t, (0, y)); y += t.height + 4
sheet.save(out)
