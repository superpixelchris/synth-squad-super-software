import sys
from PIL import Image
# px.py img x0 x1 y0 y1 : hex-ish colour codes per pixel (first letter of a palette index)
p, x0, x1, y0, y1 = sys.argv[1], *map(int, sys.argv[2:6])
im = Image.open(p).convert('RGBA'); cols = {}; keys = 'abcdefghijklmnopqrstuvwxyzABCDEFGHIJKLMNOPQRSTUVWXYZ0123456789'
print('    ' + ''.join(str(x % 10) for x in range(x0, x1 + 1)))
for y in range(y0, y1 + 1):
    s = ''
    for x in range(x0, x1 + 1):
        c = im.getpixel((x, y))
        if c[3] < 128: s += '.'; continue
        c = c[:3]
        if c not in cols: cols[c] = keys[len(cols)]
        s += cols[c]
    print('%3d %s' % (y, s))
print({v: k for k, v in cols.items()})
