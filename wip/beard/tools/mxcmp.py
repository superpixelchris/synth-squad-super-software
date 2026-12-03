# mxcmp.py DIR A B : compares the facial-hair matrix pictures of two builds (A_*.png vs B_*.png) as RGBA arrays.
# Names: <hair>_<size>_<body>_<facialhair>_<view>.png, view 0 = 3/4 front, 1 = front, 3 = 3/4 behind, 4 = behind.
import sys, os, glob, collections, numpy as np
from PIL import Image
D, a, b = sys.argv[1], sys.argv[2], sys.argv[3]
VN = {'0': '3/4 front', '1': 'front', '3': '3/4 behind', '4': 'behind'}
tot = collections.Counter(); chg = collections.Counter(); px = collections.Counter(); rows = collections.defaultdict(set); ex = collections.defaultdict(list)
for f in sorted(glob.glob(os.path.join(D, a + '_*.png'))):
    n = os.path.basename(f)[len(a) + 1:-4]; p = n.split('_'); hair, size, body, fh, v = p
    g = os.path.join(D, b + '_' + n + '.png'); A = np.array(Image.open(f).convert('RGBA')); B = np.array(Image.open(g).convert('RGBA'))
    kind = 'none' if fh == 'none' else fh.split('-')[0]; key = (VN[v], size, body, kind); tot[key] += 1
    m = (A != B).any(2)
    if m.any():
        ys = np.nonzero(m)[0]; chg[key] += 1; px[key] += int(m.sum()); rows[key].update(range(int(ys.min()), int(ys.max()) + 1)); ex[key].append(hair + '/' + fh)
print('%d pictures compared' % sum(tot.values()))
print('%-11s %-8s %-6s %-9s %6s %6s %7s  %s' % ('view', 'height', 'body', 'facial', 'total', 'differ', 'pixels', 'rows'))
for k in sorted(tot):
    r = sorted(rows[k]); print('%-11s %-8s %-6s %-9s %6d %6d %7d  %s' % (k + (tot[k], chg[k], px[k], ('%d-%d' % (r[0], r[-1])) if r else '')))
hs = collections.Counter(e.split('/')[0] for k in ex for e in ex[k]); print('changed pictures by hairstyle:', dict(hs))
