# A quick enlarged strip of named pictures from one folder:  python3 wip/teen-props/strip.py <dir> <out.png> <scale> name1 name2 ...
import sys
from PIL import Image
d, out, sc = sys.argv[1], sys.argv[2], int(sys.argv[3]); names = sys.argv[4:]
ims = [Image.open('%s/%s.png' % (d, n)).convert('RGBA') for n in names]
W = sum(i.width for i in ims); H = max(i.height for i in ims)
c = Image.new('RGBA', (W, H), (150, 150, 160, 255)); x = 0
for i in ims: c.alpha_composite(i, (x, 0)); x += i.width
c.resize((W * sc, H * sc), Image.NEAREST).save(out)
