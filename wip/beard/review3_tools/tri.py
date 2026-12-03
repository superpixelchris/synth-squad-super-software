# tri.py OUT SCALE y0 y1 "label:dir1,dir2,..." name... : side by side columns of the same picture from several folders, rows y0..y1, labelled
import sys, os, numpy as np
from PIL import Image, ImageDraw
out, S, y0, y1, spec = sys.argv[1], int(sys.argv[2]), int(sys.argv[3]), int(sys.argv[4]), sys.argv[5]; names = sys.argv[6:]
labels, dirs = spec.split(':'); labels = labels.split(','); dirs = dirs.split(',')
def comp(img):
    al = img[..., 3:4] / 255.0; o = np.zeros(img.shape[:2] + (3,)); o[:] = 150; return (img[..., :3] * al + o * (1 - al)).astype(np.uint8)
rows = []
for n in names:
    ims = [np.asarray(Image.open(f'{d}/{n}').convert('RGBA')).astype(float) for d in dirs]
    al = np.nonzero(np.any([(i[..., 3] > 0).any(0) for i in ims], 0))[0]; x0, x1 = max(0, al.min() - 2), min(80, al.max() + 3)
    parts = []
    for i in ims: parts += [comp(i)[y0:y1, x0:x1], np.full((y1 - y0, 1, 3), 255, np.uint8)]
    r = np.concatenate(parts[:-1], 1); im = Image.fromarray(r).resize((r.shape[1] * S, r.shape[0] * S), Image.NEAREST)
    can = Image.new('RGB', (im.width, im.height + 14), (255, 255, 255)); can.paste(im, (0, 14))
    ImageDraw.Draw(can).text((2, 1), n + '   ' + ' | '.join(labels), fill=(0, 0, 0)); rows.append(can)
W = max(r.width for r in rows); H = sum(r.height + 4 for r in rows); sh = Image.new('RGB', (W, H), (255, 255, 255)); y = 0
for r in rows: sh.paste(r, (0, y)); y += r.height + 4
sh.save(out)
