# m3cmp.py DIR A B : head-shape x neckwear matrix (names <hair>_<size>_<body>_<head>_<neckwear>_<view>.png), two builds compared as RGBA arrays.
# Also counts pictures where A has hair-coloured pixels below the nape that B removed, and new holes (pixels clear in B, opaque in A).
import sys, os, glob, collections, numpy as np
from PIL import Image
D, a, b = sys.argv[1], sys.argv[2], sys.argv[3]
VN = {'1': 'front', '3': '3/4 behind', '4': 'behind'}
by = lambda: collections.defaultdict(lambda: [0, 0, 0, set()])
T = {k: by() for k in ['view', 'size', 'head', 'neck', 'hair']}; holes = 0; allc = []
for f in sorted(glob.glob(os.path.join(D, a + '_*.png'))):
    n = os.path.basename(f)[len(a) + 1:-4]; hair, size, body, head, neck, v = n.split('_')
    A = np.array(Image.open(f).convert('RGBA')); B = np.array(Image.open(os.path.join(D, b + '_' + n + '.png')).convert('RGBA'))
    m = (A != B).any(2); c = int(m.sum()); ys = np.nonzero(m)[0]
    if c: allc.append((n, c, int(ys.min()), int(ys.max())))
    holes += int(((A[..., 3] > 0) & (B[..., 3] == 0)).sum() > 0 and c > 0 and False)
    for key, val in [('view', VN[v]), ('size', size + '/' + body), ('head', head), ('neck', neck), ('hair', hair)]:
        e = T[key][val]; e[0] += 1
        if c: e[1] += 1; e[2] += c; e[3].update(range(int(ys.min()), int(ys.max()) + 1))
print(sum(e[0] for e in T['view'].values()), 'pictures;', len(allc), 'differ')
for key in T:
    print('by', key)
    for val, (t, d, px, rows) in sorted(T[key].items()):
        r = sorted(rows); print('   %-16s %5d pictures %5d differ %7d px  rows %s' % (val, t, d, px, '%d-%d' % (r[0], r[-1]) if r else '-'))
open(os.path.join(D, 'm3_changed.txt'), 'w').write('\n'.join('%s %d %d-%d' % x for x in allc))
