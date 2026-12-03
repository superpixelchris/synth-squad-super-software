import sys, glob, os, numpy as np
from PIL import Image
# abcmp.py DIR A B : every picture A_* vs B_*: which differ, pixel count and rows
D, a, b = sys.argv[1:4]; tot = {}; same = 0
for f in sorted(glob.glob(f'{D}/{a}_*.png')):
    n = os.path.basename(f)[len(a) + 1:-4]
    A = np.array(Image.open(f).convert('RGBA')); B = np.array(Image.open(f'{D}/{b}_{n}.png').convert('RGBA'))
    m = (A != B).any(2)
    k = '_'.join(n.split('_')[1:])
    tot.setdefault(k, [0, 0, 0, set()]); tot[k][0] += 1
    if m.any():
        ys, xs = np.where(m); tot[k][1] += 1; tot[k][2] += int(m.sum()); tot[k][3] |= set(ys.tolist())
        if len(sys.argv) > 4: print(n, int(m.sum()), 'rows', ys.min(), ys.max(), 'cols', xs.min(), xs.max())
for k, (n, d, px, rows) in sorted(tot.items()):
    print('%-22s %3d pictures, %3d differ, %5d px, rows %s' % (k, n, d, px, sorted(rows)))
