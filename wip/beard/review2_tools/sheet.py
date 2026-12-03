import sys, json, numpy as np
from PIL import Image, ImageDraw
# sheet.py OUT.png SCALE file1 file2 ...   (main | branch | diff) per file, cropped round the change
import os; S=os.environ.get('D','/tmp/claude-0/-home-user-synth-squad-super-software/eaf9a1d9-0e30-5d59-b999-26ab14ee101d/scratchpad/out')
out, sc, files = sys.argv[1], int(sys.argv[2]), sys.argv[3:]
BG = (60, 60, 80, 255)
tiles = []
for f in files:
    a = np.array(Image.open(S+'/main/'+f).convert('RGBA')); b = np.array(Image.open(S+'/br/'+f).convert('RGBA'))
    d = (a.astype(int) != b.astype(int)).any(2); ys, xs = np.nonzero(d) if d.any() else (np.array([40]), np.array([40]))
    y0 = max(0, ys.min() - 22); y1 = min(128, ys.max() + 12); x0 = max(0, min(xs.min(), 40) - 18); x1 = min(80, max(xs.max(), 40) + 18)
    def show(arr, hl=False):
        im = Image.new('RGBA', (80, 128), BG); im.alpha_composite(Image.fromarray(arr))
        if hl:
            p = np.array(im); p[d] = [255, 0, 255, 255]; im = Image.fromarray(p)
        return im.crop((x0, y0, x1, y1)).resize(((x1 - x0) * sc, (y1 - y0) * sc), Image.NEAREST)
    row = [show(a), show(b), show(b, True)]
    w = sum(r.width for r in row) + 2 * sc; h = row[0].height + 14
    t = Image.new('RGBA', (w, h), (30, 30, 30, 255)); x = 0
    for r in row: t.paste(r, (x, 14)); x += r.width + sc
    ImageDraw.Draw(t).text((2, 1), f + '  rows %d-%d   main | branch | changed' % (ys.min(), ys.max()), fill=(255, 255, 255, 255))
    tiles.append(t)
W = max(t.width for t in tiles); H = sum(t.height + 4 for t in tiles)
sheet = Image.new('RGBA', (W, H), (30, 30, 30, 255)); y = 0
for t in tiles: sheet.paste(t, (0, y)); y += t.height + 4
sheet.save(out)
