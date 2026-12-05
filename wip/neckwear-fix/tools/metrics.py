import sys, os
from PIL import Image
import numpy as np
from scipy import ndimage
# metrics.py cmpfile dirA dirB : for each differing image, count holes (enclosed clear areas <= 6 px), stray pixels (opaque with <= 1 opaque 4-neighbour),
# and unlined edge pixels (opaque, next to clear, and not darker than the figure's line: luminance above a threshold relative to its neighbours)
cmpf, A, B = sys.argv[1:4]
names = [l.split()[0] for l in open(cmpf).read().splitlines()[1:]]
def ld(p): return np.array(Image.open(p).convert('RGBA')).astype(int)
def metr(a):
    op = a[..., 3] > 128
    lab, n = ndimage.label(~op)
    sizes = ndimage.sum(np.ones_like(lab), lab, range(1, n + 1))
    border = set(np.unique(np.concatenate([lab[0], lab[-1], lab[:, 0], lab[:, -1]])))
    holes = sum(int(s) for i, s in enumerate(sizes, 1) if i not in border and s <= 6)
    p = np.pad(op, 1); nb = p[:-2, 1:-1].astype(int) + p[2:, 1:-1] + p[1:-1, :-2] + p[1:-1, 2:]
    stray = int((op & (nb <= 1)).sum())
    lum = a[..., :3].sum(2)
    edge = op & (nb < 4)
    unlined = int((edge & (lum > 450)).sum())   # a light pixel on the figure's edge (the line is dark)
    return holes, stray, unlined
tot = np.zeros((2, 3), int); worse = []
for n in names:
    ma, mb = metr(ld(A + '/' + n)), metr(ld(B + '/' + n))
    tot[0] += ma; tot[1] += mb
    if any(y > x for x, y in zip(ma, mb)): worse.append((n, ma, mb))
print('images', len(names), 'totals today (holes, stray, unlined edge)', tot[0].tolist(), 'now', tot[1].tolist())
for w in worse: print('WORSE', *w)
