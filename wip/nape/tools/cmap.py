import sys
from PIL import Image
# cmap.py y0 y1 x0 x1 files: prints a letter map of colours (shared legend)
y0, y1, x0, x1 = map(int, sys.argv[1:5]); leg = {}
for f in sys.argv[5:]:
    im = Image.open(f).convert('RGBA'); print(f.split('/')[-1])
    for y in range(y0, y1):
        s = ''
        for x in range(x0, x1):
            r, g, b, a = im.getpixel((x, y))
            if a < 128: s += '.'; continue
            k = '#%02x%02x%02x' % (r, g, b)
            if k not in leg: leg[k] = 'ABCDEFGHIJKLMNOPQRSTUVWXYZabcdefghijklmnopqrstuvwxyz0123456789'[len(leg)]
            s += leg[k]
        print('  %3d %s' % (y, s))
print(leg)
