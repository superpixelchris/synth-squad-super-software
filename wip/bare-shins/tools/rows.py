#!/usr/bin/env python3
"""Print pixel rows side by side: python3 rows.py NAME VIEW(q|f|qb|b) Y0 Y1 DIR [DIR2] [-o]
original | DIR new body [| DIR2 new body]. One letter per colour (by first appearance), '.' clear. -o: today's body instead of new."""
import sys, os, numpy as np
from PIL import Image
REPO = os.path.abspath(os.path.join(os.path.dirname(os.path.abspath(__file__)), '..', '..', '..'))
a = [x for x in sys.argv[1:] if x != '-o']; t = 'o' if '-o' in sys.argv else 'n'
n, v, y0, y1 = a[0], a[1], int(a[2]), int(a[3]); dirs = a[4:]
i = ['q', 'f', 'qb', 'b'].index(v)
og = np.asarray(Image.open(os.path.join(REPO, 'cast_originals_2026-11-30', 'pictures', n + '_4views_1x.png')).convert('RGBA'))[:, i * 80:i * 80 + 80]
ims = [og] + [np.asarray(Image.open(os.path.join(d, 'cast_%s_%s_%s.png' % (n, t, v))).convert('RGBA')) for d in dirs]
key = {}
def ch(p):
    if p[3] < 128: return '.'
    k = tuple(int(c) for c in p[:3])
    if k not in key: key[k] = 'abcdefghijklmnopqrstuvwxyzABCDEFGHIJKLMNOPQRSTUVWXYZ0123456789'[len(key) % 62]
    return key[k]
X0, X1 = 22, 58
for y in range(y0, y1 + 1): print('%3d ' % y + ' | '.join(''.join(ch(im[y, x]) for x in range(X0, X1)) for im in ims))
for k, c in key.items(): print(c, k)
