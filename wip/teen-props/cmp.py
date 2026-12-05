# Compares two folders of pictures made by render.js, pixel for pixel (arrays, never ImageChops on RGBA).
#   python3 wip/teen-props/cmp.py <dir A> <dir B> [noise dir: a second run of A]
# Prints, per group (body, size, prop or none), how many pictures were compared and how many differ; with -v every differing picture and its rows.
import sys, os, collections
import numpy as np
from PIL import Image
args = [a for a in sys.argv[1:] if a != '-v']; verbose = '-v' in sys.argv
A, B = args[0], args[1]; N = args[2] if len(args) > 2 else None
L = lambda d, n: np.array(Image.open(os.path.join(d, n)).convert('RGBA'))
grp = collections.OrderedDict(); noise = []
for n in sorted(os.listdir(A)):
    if not n.endswith('.png') or not os.path.exists(os.path.join(B, n)): continue
    who, rig, size, prop, state, view = n[:-4].split('_')
    a, b = L(A, n), L(B, n); d = (a != b).any(2)
    if N and os.path.exists(os.path.join(N, n)):
        dn = (a != L(N, n)).any(2)
        if dn.any(): noise.append((n, int(dn.sum())))
    key = (rig, size, 'no prop' if prop == 'none' else 'hip prop' if prop == 'Keys' else 'held prop')
    g = grp.setdefault(key, [0, 0, []]); g[0] += 1
    if d.any():
        g[1] += 1; ys = np.where(d.any(1))[0]; xs = np.where(d.any(0))[0]; g[2].append((n, int(d.sum()), int(ys[0]) - 16, int(ys[-1]) - 16, int(xs[0]) - 20, int(xs[-1]) - 20))
tot = [0, 0]
for k, g in sorted(grp.items()):
    tot[0] += g[0]; tot[1] += g[1]; print('%-4s %-8s %-9s compared %4d  differ %4d' % (k + (g[0], g[1])))
    if verbose:
        for d in g[2]: print('     %s  %d px, rows %d-%d, columns %d-%d' % d)
print('total compared %d, differ %d' % tuple(tot))
if N: print('noise (same build, two runs): %d pictures differ' % len(noise), noise[:12])
