# cmp3.py A B OUTJSON : compare every A/*.png with B/*.png. Per differing picture: pixels, rows, lost (opaque->clear), gained, recoloured,
# new enclosed background holes (clear in B, not reachable from border; not so in A), holes lost.
import os, sys, json, collections, numpy as np
from PIL import Image
from collections import deque
A, B, OUT = sys.argv[1:4]
def enclosed(al):
    bg = ~al; H, W = bg.shape; o = np.zeros_like(bg); q = deque()
    for y in range(H):
        for x in (0, W - 1):
            if bg[y, x] and not o[y, x]: o[y, x] = 1; q.append((y, x))
    for x in range(W):
        for y in (0, H - 1):
            if bg[y, x] and not o[y, x]: o[y, x] = 1; q.append((y, x))
    while q:
        y, x = q.popleft()
        for yy, xx in ((y+1, x), (y-1, x), (y, x+1), (y, x-1)):
            if 0 <= yy < H and 0 <= xx < W and bg[yy, xx] and not o[yy, xx]: o[yy, xx] = 1; q.append((yy, xx))
    return bg & ~o
rows = []
for f in sorted(os.listdir(B)):
    if not f.endswith('.png'): continue
    a = np.asarray(Image.open(os.path.join(A, f)).convert('RGBA')).astype(int); b = np.asarray(Image.open(os.path.join(B, f)).convert('RGBA')).astype(int)
    v = f.rsplit('_', 1)[1][:-4]; grp = f.split('_')[0]
    d = (a != b).any(2)
    r = dict(f=f, v=v, g=grp, n=int(d.sum()))
    if r['n']:
        ys, xs = np.nonzero(d); oa = a[..., 3] > 127; ob = b[..., 3] > 127
        ea = enclosed(oa); eb = enclosed(ob); nh = eb & ~ea
        r.update(r0=int(ys.min()), r1=int(ys.max()), c0=int(xs.min()), c1=int(xs.max()), lost=int((oa & ~ob).sum()), gain=int((~oa & ob).sum()),
                 recol=int((d & oa & ob).sum()), newhole=int(nh.sum()), newholes=[[int(y), int(x)] for y, x in zip(*np.nonzero(nh))][:12])
    rows.append(r)
json.dump(rows, open(OUT, 'w'))
tot = collections.Counter(); dif = collections.Counter()
for r in rows:
    k = (r['g'][:3], r['v']); tot[k] += 1; dif[k] += bool(r['n'])
for k in sorted(tot): print(k, tot[k], 'differ', dif[k])
print('total', len(rows), 'differ', sum(1 for r in rows if r['n']))
print('front-diff', [r['f'] for r in rows if r['n'] and r['v'] in ('0', '1')][:20])
nh = [(r['f'], r['newhole'], r['r0'], r['r1']) for r in rows if r.get('newhole')]
print('newholes', len(nh)); [print('  ', x) for x in nh]
