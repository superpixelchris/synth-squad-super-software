#!/usr/bin/env python3
"""python3 txt6.py PNG y0 y1 x0 x1: the crop as characters, one per pixel: '.' clear, then a letter per distinct colour (legend below)"""
import sys, numpy as np
from PIL import Image
a = np.asarray(Image.open(sys.argv[1]).convert('RGBA')); y0, y1, x0, x1 = map(int, sys.argv[2:6]); leg = {}
print('    ' + ''.join(str(x % 10) for x in range(x0, x1)))
for y in range(y0, y1):
    s = ''
    for x in range(x0, x1):
        p = tuple(int(v) for v in a[y, x])
        if p[3] < 128: s += '.'; continue
        if p[:3] not in leg: leg[p[:3]] = 'ABCDEFGHIJKLMNOPQRSTUVWXYZabcdefghijklmnopqrstuvwxyz0123456789'[len(leg)]
        s += leg[p[:3]]
    print('%3d %s' % (y, s))
print('  '.join('%s=%s' % (v, k) for k, v in leg.items()))
