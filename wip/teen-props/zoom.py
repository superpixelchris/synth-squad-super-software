# Close-up pairs (today | now) of one region:  python3 wip/teen-props/zoom.py <dir today> <dir now> <out.png> <scale> <x0,y0,x1,y1> name1 name2 ...
# (coordinates in the 120 x 150 render.js picture: the figure's own pixel plus 20,16)
import sys
from PIL import Image
A, B, out, sc = sys.argv[1], sys.argv[2], sys.argv[3], int(sys.argv[4]); box = tuple(int(v) for v in sys.argv[5].split(',')); names = sys.argv[6:]
w, h = box[2] - box[0], box[3] - box[1]
c = Image.new('RGBA', ((2 * w + 2) * len(names), h), (36, 36, 44, 255))
for i, n in enumerate(names):
    for j, d in enumerate((A, B)):
        t = Image.new('RGBA', (120, 150), (150, 150, 160, 255)); t.alpha_composite(Image.open('%s/%s.png' % (d, n)).convert('RGBA'))
        c.paste(t.crop(box), (i * (2 * w + 2) + j * w, 0))
c.resize((c.width * sc, c.height * sc), Image.NEAREST).save(out)
