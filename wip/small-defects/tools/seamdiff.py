"""What changing the seam rule changed, between two render folders of the same shots. Usage: python3 seamdiff.py <dir A> <dir B> [prefix] [-v]
Every differing pixel is one of: closed (background in A, drawn in B, and shut in by A's figure), opened (drawn in A, background in B, and shut in by
B's figure), recoloured (drawn in both), or OTHER (anything else: not explained by a hole being closed or left open). Posed pictures have soft
edges, so only rest pictures (name ends _None, or rest_/old_) are split this way; the others are just counted."""
import sys, glob, os, numpy as np
from PIL import Image
from scipy import ndimage as ndi
A, B = sys.argv[1], sys.argv[2]; PRE = sys.argv[3] if len(sys.argv) > 3 and sys.argv[3] != '-v' else ''; V = '-v' in sys.argv
def enclosed(a):
    hl, hn = ndi.label(~a); border = set(hl[0]) | set(hl[-1]) | set(hl[:, 0]) | set(hl[:, -1]); m = np.zeros_like(a)
    for i in range(1, hn + 1):
        if i not in border: m |= hl == i
    return m
T = dict(pictures=0, differ=0, closed=0, opened=0, recoloured=0, other=0, posed_differ=0, posed_px=0); bad = []
for f in sorted(glob.glob(os.path.join(A, PRE + '*.png'))):
    if f.endswith('_own.png'): continue
    g = os.path.join(B, os.path.basename(f)); n = os.path.basename(f)[:-4]
    if not os.path.exists(g): continue
    a = np.array(Image.open(f).convert('RGBA')).astype(int); b = np.array(Image.open(g).convert('RGBA')).astype(int); m = (a != b).any(2); T['pictures'] += 1
    if not m.any(): continue
    if not (n.endswith('_None') or n.startswith('rest_') or n.startswith('old_') or n.startswith('mug_') or n.startswith('pv_')): T['posed_differ'] += 1; T['posed_px'] += int(m.sum()); continue
    T['differ'] += 1; sa, sb = a[..., 3] > 127, b[..., 3] > 127; ea, eb = enclosed(sa), enclosed(sb)
    c = m & ~sa & sb & ea; o = m & sa & ~sb & eb; r = m & sa & sb; x = m & ~c & ~o & ~r
    T['closed'] += int(c.sum()); T['opened'] += int(o.sum()); T['recoloured'] += int(r.sum()); T['other'] += int(x.sum())
    if x.any(): ys, xs = np.nonzero(x); bad.append('%s %d other px x%d-%d y%d-%d' % (n, x.sum(), xs.min() - 35, xs.max() - 35, ys.min() - 12, ys.max() - 12))
    if V: print(n, 'closed', int(c.sum()), 'opened', int(o.sum()), 'recoloured', int(r.sum()), 'other', int(x.sum()))
print(T)
for l in bad: print('  ', l)
