#!/usr/bin/env python3
"""Print pixel rows of any pictures side by side: python3 prow.py Y0 Y1 a.png b.png ...   ('.' clear, one letter per colour)"""
import sys, numpy as np
from PIL import Image
y0, y1 = int(sys.argv[1]), int(sys.argv[2]); ims = [np.asarray(Image.open(f).convert('RGBA')) for f in sys.argv[3:]]; key = {}
def ch(p):
    if p[3] < 128: return '.'
    k = tuple(int(c) for c in p[:3])
    if k not in key: key[k] = 'abcdefghijklmnopqrstuvwxyzABCDEFGHIJKLMNOPQRSTUVWXYZ0123456789'[len(key) % 62]
    return key[k]
for y in range(y0, y1 + 1): print('%3d ' % y + ' | '.join(''.join(ch(im[y, x]) for x in range(24, 58)) for im in ims))
