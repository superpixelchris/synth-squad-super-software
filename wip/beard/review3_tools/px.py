# px.py name y0 y1 x0 x1 : prints main and branch pixels as palette letters (shared legend)
import sys, os, numpy as np
from PIL import Image
R = os.path.dirname(os.path.abspath(__file__)) + '/..'
n, y0, y1, x0, x1 = sys.argv[1], *map(int, sys.argv[2:6])
A = [np.asarray(Image.open(f'{R}/{d}/{n}').convert('RGBA')) for d in ('main', 'br')]
pal = {}; L = 'abcdefghijklmnopqrstuvwxyzABCDEFGHIJKLMNOPQRSTUVWXYZ0123456789'
def ch(p):
    if p[3] < 128: return '.'
    k = tuple(int(v) for v in p[:3])
    if k not in pal: pal[k] = L[len(pal) % len(L)]
    return pal[k]
for y in range(y0, y1):
    print('%3d ' % y + ''.join(ch(A[0][y, x]) for x in range(x0, x1)) + '   ' + ''.join(ch(A[1][y, x]) for x in range(x0, x1)))
print(' '.join(f'{v}={k}' for k, v in pal.items()))
