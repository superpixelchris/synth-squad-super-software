import sys, os, glob, json
from PIL import Image
import numpy as np
# cmp.py dirA dirB [dirA2 (noise rerun of A)]  -> per image: differing px count, bbox
A, B = sys.argv[1], sys.argv[2]; A2 = sys.argv[3] if len(sys.argv) > 3 else None
def ld(p): return np.array(Image.open(p).convert('RGBA')).astype(int)
names = sorted(os.path.basename(p) for p in glob.glob(A + '/*.png'))
nd = 0; rows = []
for n in names:
    if not os.path.exists(B + '/' + n): rows.append((n, 'MISSING')); continue
    a, b = ld(A + '/' + n), ld(B + '/' + n)
    d = (a != b).any(2)
    if A2 and os.path.exists(A2 + '/' + n):
        noise = (a != ld(A2 + '/' + n)).any(2); d = d & ~noise
    if d.any():
        ys, xs = np.nonzero(d); nd += 1
        rows.append((n, int(d.sum()), int(xs.min()), int(xs.max()), int(ys.min()), int(ys.max())))
print('images', len(names), 'differing', nd)
for r in rows: print(*r)
