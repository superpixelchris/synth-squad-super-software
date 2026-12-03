# edge2.py DIRA DIRB : per picture present in both: differing?, new enclosed holes, outer-edge pixels lighter in B (outline lost); front views flagged
import os, sys, numpy as np, collections
from PIL import Image
from collections import deque
A, B = sys.argv[1:3]
lum = lambda a: a[..., 0] * 0.299 + a[..., 1] * 0.587 + a[..., 2] * 0.114
def edge(al):
    p = np.pad(al, 1); return al & ~(p[:-2, 1:-1] & p[2:, 1:-1] & p[1:-1, :-2] & p[1:-1, 2:])
def enclosed(al):
    bg = ~al; H, W = bg.shape; o = np.zeros_like(bg); q = deque([(y, x) for y in range(H) for x in (0, W - 1)] + [(y, x) for x in range(W) for y in (0, H - 1)])
    while q:
        y, x = q.popleft()
        if 0 <= y < H and 0 <= x < W and bg[y, x] and not o[y, x]: o[y, x] = 1; q.extend(((y+1, x), (y-1, x), (y, x+1), (y, x-1)))
    return bg & ~o
st = collections.Counter(); hits = []
for f in sorted(os.listdir(B)):
    if not f.endswith('.png') or not os.path.exists(os.path.join(A, f)): continue
    a = np.asarray(Image.open(os.path.join(A, f)).convert('RGBA')).astype(float); b = np.asarray(Image.open(os.path.join(B, f)).convert('RGBA')).astype(float)
    v = f.rsplit('_', 1)[1][:-4]; st['pics', v] += 1
    if not (a != b).any(): continue
    st['differ', v] += 1
    oa, ob = a[..., 3] > 127, b[..., 3] > 127
    nh = int((enclosed(ob) & ~enclosed(oa)).sum())
    lost = edge(oa) & edge(ob) & (lum(b) - lum(a) > 12)
    if nh: st['newhole', v] += 1
    if lost.any(): st['edgelost', v] += 1
    if nh or lost.any(): hits.append((f, nh, int(lost.sum()), [(int(y), int(x)) for y, x in zip(*np.nonzero(lost))][:4]))
for k in sorted(st): print(k, st[k])
for h in hits: print(h)
