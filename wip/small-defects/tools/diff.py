"""Pixel differences between two render folders. Usage: python3 diff.py <dirA> <dirB> [prefix] [-v]
Prints pictures that differ (count and bounding box in figure coordinates) and the totals."""
import sys, glob, os, numpy as np
from PIL import Image
A, B = sys.argv[1], sys.argv[2]; PRE = sys.argv[3] if len(sys.argv) > 3 and sys.argv[3] != '-v' else ''; V = '-v' in sys.argv
n = d = px = 0
for f in sorted(glob.glob(os.path.join(A, PRE + '*.png'))):
    if f.endswith('_own.png'): continue
    g = os.path.join(B, os.path.basename(f))
    if not os.path.exists(g): continue
    a = np.array(Image.open(f).convert('RGBA')).astype(int); b = np.array(Image.open(g).convert('RGBA')).astype(int); n += 1
    m = (a != b).any(2)
    if m.any():
        d += 1; px += int(m.sum()); ys, xs = np.nonzero(m)
        if V: print(os.path.basename(f)[:-4], int(m.sum()), 'x%d-%d y%d-%d' % (xs.min() - 35, xs.max() - 35, ys.min() - 12, ys.max() - 12))
print('compared', n, 'differ', d, 'pixels', px)
