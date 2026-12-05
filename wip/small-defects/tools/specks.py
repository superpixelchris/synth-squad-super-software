"""Holes the new body adds at rest. Usage: python3 specks.py <old dir> <new dir> [-v]
Pairs old_<s>_<v>.png with rn_<s>_<v>_None.png (random looks) and reports, per view:
 new specks: enclosed background of 1-2 px in the new picture that is not a speck in today's picture;
 new holes:  enclosed background of 3-12 px in the new picture where today's picture is solid (every pixel)."""
import sys, glob, os, numpy as np
from PIL import Image
from scipy import ndimage as ndi
O, N = sys.argv[1], sys.argv[2]; V = '-v' in sys.argv
def holes(A):
    hl, hn = ndi.label(~A); border = set(hl[0]) | set(hl[-1]) | set(hl[:, 0]) | set(hl[:, -1]); out = []
    for i in range(1, hn + 1):
        if i in border: continue
        m = hl == i; out.append((int(m.sum()), m))
    return out
tot = {}
for f in sorted(glob.glob(os.path.join(O, 'old_*.png'))):
    b = os.path.basename(f)[4:-4]; s, v = b.rsplit('_', 1); g = os.path.join(N, 'rn_%s_%s_None.png' % (s, v))
    if not os.path.exists(g): g = os.path.join(N, 'rest_%s_1_%s.png' % (s, v))
    if not os.path.exists(g): continue
    a = np.array(Image.open(f).convert('RGBA'))[..., 3] > 127; n = np.array(Image.open(g).convert('RGBA'))[..., 3] > 127
    osp = np.zeros_like(a)
    for k, m in holes(a):
        if k <= 2: osp |= m
    for k, m in holes(n):
        ys, xs = np.nonzero(m); where = '%s_%s %d@%d,%d' % (s, v, k, xs.min() - 35, ys.min() - 12)
        if k <= 2 and not osp[m].all(): tot.setdefault('speck ' + v, []).append(where)
        elif 3 <= k <= 12 and a[m].all(): tot.setdefault('hole ' + v, []).append(where)
        elif k <= 2: tot.setdefault('drawn speck ' + v, []).append(where)
for k in sorted(tot): print(k, len(tot[k]), ' '.join(tot[k][:40]) if V else '')
