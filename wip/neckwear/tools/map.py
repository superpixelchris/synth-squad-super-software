import sys
from PIL import Image
# map.py path viewIndex x0 x1 y0 y1  -> letter map by colour class
p, vi, x0, x1, y0, y1 = sys.argv[1], int(sys.argv[2]), *map(int, sys.argv[3:7])
im = Image.open(p).convert('RGBA')
if vi >= 0: im = im.crop((vi * 80, 0, vi * 80 + 80, 128))
def cls(c):
    r, g, b, a = c
    if a < 128: return '.'
    if r > 215 and g > 215 and b > 205: return 'W'      # muffler light
    if abs(r - g) < 40 and b > r and b >= 150 and r >= 130: return 'w' if r > 180 else 'h'   # grey-blue: muffler shade / hair
    if r > 220 and g > 150 and b > 120: return 's'       # skin
    if r > 140 and g < 140 and b < 100: return 'c'       # coat
    if g > r and g > b: return 'g'
    if r < 70 and g < 70 and b < 70: return 'k'
    return '?'
print('     ' + ''.join(str(x % 10) for x in range(x0, x1 + 1)), ' (cols %d-%d)' % (x0, x1))
for y in range(y0, y1 + 1):
    row = ''.join(cls(im.getpixel((x, y))) for x in range(x0, x1 + 1))
    print('%3d  %s' % (y, row))
