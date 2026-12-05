#!/usr/bin/env python3
"""Which pictures differ between two render folders: python3 same.py DIR_A DIR_B [name-filter]   (prints the count of differing pixels per picture)"""
import sys, os, numpy as np
from PIL import Image
a, b = sys.argv[1:3]; f = sys.argv[3] if len(sys.argv) > 3 else ''; n = d = 0
for fn in sorted(os.listdir(a)):
    if not fn.endswith('.png') or f not in fn or not os.path.exists(os.path.join(b, fn)): continue
    A = np.asarray(Image.open(os.path.join(a, fn)).convert('RGBA')); B = np.asarray(Image.open(os.path.join(b, fn)).convert('RGBA')); n += 1
    k = int((A != B).any(2).sum()) if A.shape == B.shape else -1
    if k: d += 1; print('  %-50s %d px' % (fn, k))
print('%d compared, %d differ' % (n, d))
