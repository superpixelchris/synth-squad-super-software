#!/usr/bin/env python3
"""python3 skin6.py DIR: for each sk_ look, does the figure's shape (alpha) or its non-skin pixels depend on the skin tone? (back views)"""
import sys, os, re, numpy as np
from PIL import Image
from collections import defaultdict
D = sys.argv[1]; G = defaultdict(dict)
for n in os.listdir(D):
    m = re.match(r'(sk_\d+_.*)_s(\d)_(\d)\.png$', n)
    if m: G[(m.group(1), m.group(3))][int(m.group(2))] = np.asarray(Image.open(os.path.join(D, n)).convert('RGBA'))
shape = 0; bad = []
for k, d in sorted(G.items()):
    al = {s: d[s][..., 3] > 127 for s in d}; ref = al[min(al)]
    diff = [s for s in al if (al[s] != ref).any()]
    if diff:
        shape += 1; s = diff[0]; ys, xs = np.nonzero(al[s] != ref); bad.append((k[0], 'v' + k[1], 'skins', sorted(diff), 'rows %d-%d cols %d-%d' % (ys.min(), ys.max(), xs.min(), xs.max())))
print(D, 'groups', len(G), 'shape depends on skin', shape)
for b in bad: print(' ', *b)
