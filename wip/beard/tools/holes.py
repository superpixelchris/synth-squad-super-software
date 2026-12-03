# holes.py DIR A B : for every picture A_*.png / B_*.png that differs, new enclosed background holes (clear pixels not reachable from the border,
# clear in B but not enclosed-clear in A) and front-view differences (names ending _1.png or _f.png / _q.png).
import os, sys, glob, numpy as np
from PIL import Image
from collections import deque
D, a, b = sys.argv[1:4]
def outside(al):
    h, w = al.shape; o = np.zeros_like(al, bool); q = deque([(y, x) for x in range(w) for y in (0, h - 1)] + [(y, x) for y in range(h) for x in (0, w - 1)])
    while q:
        y, x = q.popleft()
        if y < 0 or x < 0 or y >= h or x >= w or o[y, x] or al[y, x]: continue
        o[y, x] = True; q.extend(((y + 1, x), (y - 1, x), (y, x + 1), (y, x - 1)))
    return o
n = dif = 0; holes = []; front = []
for f in sorted(glob.glob(os.path.join(D, a + '_*.png'))):
    nm = os.path.basename(f)[len(a) + 1:]; g = os.path.join(D, b + '_' + nm)
    if not os.path.exists(g): continue
    n += 1; A = np.asarray(Image.open(f).convert('RGBA')); B = np.asarray(Image.open(g).convert('RGBA'))
    if not (A != B).any(): continue
    dif += 1
    if nm.endswith(('_1.png', '_f.png', '_q.png', '_0.png')): front.append(nm)
    ea = (A[..., 3] == 0) & ~outside(A[..., 3] > 0); eb = (B[..., 3] == 0) & ~outside(B[..., 3] > 0); k = int((eb & ~ea).sum())
    if k: holes.append((nm, k))
print('%d pictures, %d differ; front/3-4 front differing: %d %s; new enclosed holes: %d %s' % (n, dif, len(front), front[:5], len(holes), holes[:10]))
