"""Explains every rest difference between two render folders of the random looks (new body).
Usage: python3 explain.py <before dir> <after dir> <wears.json> [views, e.g. f,q] [-v]
Each differing picture is split at the ankle (row 100 of the figure). Above it a difference must be one of:
  hole     only pixels added, every one of them inside an enclosed hole of the before picture
  tattoo   the look shows a tattoo (it now fits the arm and lies under sleeves)
  sleeves  a jacket over a tank-cut top (its sleeves are back)
Below it, it is the shoe and ankle rules (counted by shoe). Anything else is printed as UNEXPLAINED."""
import sys, glob, os, json, numpy as np
from PIL import Image
from scipy import ndimage as ndi
A, B, W = sys.argv[1], sys.argv[2], json.load(open(sys.argv[3])); VIEWS = sys.argv[4].split(',') if len(sys.argv) > 4 and sys.argv[4] != '-v' else ['f', 'q', 'qb', 'b']; V = '-v' in sys.argv
OY = 12; CUT = 100 + OY
def enclosed(a):
    hl, hn = ndi.label(~a); border = set(hl[0]) | set(hl[-1]) | set(hl[:, 0]) | set(hl[:, -1]); m = np.zeros_like(a)
    for i in range(1, hn + 1):
        if i not in border: m |= hl == i
    return m
tot = {}; n = 0; bad = []
def add(k, v, tag, px):
    d = tot.setdefault((v, k), [0, 0, []]); d[0] += 1; d[1] += px; d[2].append(tag)
for v in VIEWS:
    for f in sorted(glob.glob(os.path.join(A, 'rn_*_%s_None.png' % v))):
        g = os.path.join(B, os.path.basename(f))
        if not os.path.exists(g): continue
        n += 1; s = os.path.basename(f).split('_')[1]; w = W[s]
        a = np.array(Image.open(f).convert('RGBA')).astype(int); b = np.array(Image.open(g).convert('RGBA')).astype(int); m = (a != b).any(2)
        if not m.any(): continue
        up = m.copy(); up[CUT:] = False; lo = m.copy(); lo[:CUT] = False; sa, sb = a[..., 3] > 127, b[..., 3] > 127
        if lo.any(): add('feet: ' + str(w['shoe']), v, s, int(lo.sum()))
        if up.any():
            added = up & ~sa & sb; other = up & ~added
            if not other.any() and (enclosed(sa) | ~added)[added].all(): add('hole filled', v, s, int(up.sum()))
            elif w['tat']: add('tattoo', v, s, int(up.sum()))
            elif w['tank'] and w['jacket']: add('jacket sleeves over a tank top', v, s, int(up.sum()))
            else: add('UNEXPLAINED', v, s, int(up.sum())); ys, xs = np.nonzero(up); bad.append('%s_%s %dpx x%d-%d y%d-%d %s' % (s, v, up.sum(), xs.min() - 35, xs.max() - 35, ys.min() - OY, ys.max() - OY, json.dumps(w)))
print('pictures compared', n)
for (v, k) in sorted(tot): d = tot[(v, k)]; print('%-3s %-34s pictures %4d  pixels %6d  %s' % (v, k, d[0], d[1], ' '.join(d[2][:30]) if V else ''))
for x in bad: print('  ', x)
