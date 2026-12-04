#!/usr/bin/env python3
"""python3 still6.py DIR: posed with the head and torso still (sit: legs only), back views: the head and collar rows (the rows down to 14 below
the head's lowest hair-or-skin row... simply rows 0 to the top of the arms' reach: we compare rows 0..(neck+8)) must match the rest picture.
We compare the whole picture above the row where the sit pose first changes anything in main (main's own sit vs rest), per look."""
import sys, os, re, numpy as np
from PIL import Image
D, M = sys.argv[1], sys.argv[2]; L = lambda d, p: np.asarray(Image.open(os.path.join(d, p)).convert('RGBA')).astype(int)
n = bad = 0
for f in sorted(os.listdir(D)):
    m = re.match(r'(p.+)_sit_([34])\.png$', f)
    if not m: continue
    r = m.group(1) + '_rest_' + m.group(2) + '.png'
    dm = (L(M, f) != L(M, r)).any(2); y0 = int(np.nonzero(dm.any(1))[0].min()) if dm.any() else 128   # rows main's sit leaves alone
    db = (L(D, f) != L(D, r)).any(2)[:y0]; n += 1
    if db.any(): bad += 1; ys, xs = np.nonzero(db); print('  differs from rest above row', y0, f, 'rows %d-%d cols %d-%d px %d' % (ys.min(), ys.max(), xs.min(), xs.max(), db.sum()))
print(D, 'sit (legs only) vs rest, above the rows main changes:', n, 'pictures,', bad, 'differ')
