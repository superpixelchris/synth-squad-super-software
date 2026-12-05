# python3 rvt/zoom.py out.png scale "label|dirA/f.png|dirB/f.png[|x0,y0,x1,y1]" ... : rows of main | branch | diff mask, enlarged
import sys
from PIL import Image, ImageDraw
import numpy as np
out, S = sys.argv[1], int(sys.argv[2]); rows = []
for spec in sys.argv[3:]:
    p = spec.split('|'); lab, A, B = p[0], Image.open(p[1]).convert('RGBA'), Image.open(p[2]).convert('RGBA')
    box = tuple(map(int, p[3].split(','))) if len(p) > 3 else (0, 0, A.width, A.height)
    a, b = A.crop(box), B.crop(box); d = (np.asarray(a) != np.asarray(b)).any(2)
    m = Image.fromarray(np.where(d[..., None], [255, 0, 255, 255], [0, 0, 0, 0]).astype('uint8'), 'RGBA')
    bg = lambda im: Image.alpha_composite(Image.new('RGBA', im.size, (52, 56, 72, 255)), im)
    mb = Image.alpha_composite(bg(b), Image.fromarray((np.asarray(m) * [1, 1, 1, 0.55]).astype('uint8'), 'RGBA'))
    rows.append((lab, [bg(a), bg(b), mb]))
w = max(sum(im.width for im in r[1]) * S + 4 * S for r in rows); h = sum(r[1][0].height * S + 18 for r in rows)
W = Image.new('RGBA', (w, h), (20, 20, 30, 255)); D = ImageDraw.Draw(W); y = 0
for lab, ims in rows:
    D.text((4, y + 2), lab + '   (main | branch | branch with changed pixels marked)', fill=(230, 230, 230, 255)); y += 16; x = 0
    for im in ims: W.paste(im.resize((im.width * S, im.height * S), Image.NEAREST), (x, y)); x += im.width * S + 2 * S
    y += ims[0].height * S + 2
W.save(out)
