#!/usr/bin/env python3
"""Pixel diff of two pictures in a box: python3 pd.py A.png B.png [x0,y0,x1,y1]
Prints a grid ('.' same, '#' differs) and every differing pixel as  x,y  A-colour -> B-colour, with a colour legend."""
import sys
import numpy as np
from PIL import Image
a = np.array(Image.open(sys.argv[1]).convert('RGBA')).astype(int); b = np.array(Image.open(sys.argv[2]).convert('RGBA')).astype(int)
x0, y0, x1, y1 = map(int, sys.argv[3].split(',')) if len(sys.argv) > 3 else (0, 0, a.shape[1], a.shape[0])
d = (a != b).any(2)
print('differing px in box:', int(d[y0:y1, x0:x1].sum()), ' whole picture:', int(d.sum()))
print('    ' + ''.join(str(x % 10) for x in range(x0, x1)))
for y in range(y0, y1):
    if d[y, x0:x1].any(): print('%3d ' % y + ''.join('#' if d[y, x] else ('.' if a[y, x, 3] == 0 else ':') for x in range(x0, x1)))
f = lambda p: '-' if p[3] == 0 else '%d,%d,%d' % tuple(p[:3])
if '-v' in sys.argv:
    for y in range(y0, y1):
        for x in range(x0, x1):
            if d[y, x]: print('%d,%d  %s -> %s' % (x, y, f(a[y, x]), f(b[y, x])))
