#!/usr/bin/env python3
"""Pictures and pixels that differ between two render folders: python3 diff.py DIR_A DIR_B
Grouped by set (cast / random), body (o = today's, n = new) and view."""
import sys, os, glob, collections, numpy as np
from PIL import Image
a, b = sys.argv[1], sys.argv[2]; T = collections.OrderedDict()
for sub in ('cast', 'rnd'):
    for p in sorted(glob.glob(os.path.join(a, sub, '*.png'))):
        n = os.path.basename(p); body, view = n[:-4].split('_')[-2:]
        A = np.asarray(Image.open(p).convert('RGBA')); B = np.asarray(Image.open(os.path.join(b, sub, n)).convert('RGBA'))
        d = int((A != B).any(2).sum()); sil = int(((A[..., 3] > 0) != (B[..., 3] > 0)).sum())
        t = T.setdefault((sub, body, view), [0, 0, 0, 0, []]); t[0] += 1; t[1] += d > 0; t[2] += d; t[3] += sil
        if d and len(t[4]) < 200: t[4].append('%s:%d' % (n[:-4], d))
print('| set | body | view | pictures | changed | pixels | outline px | which |\n|---|---|---|---|---|---|---|---|')
for (s, bo, v), t in T.items(): print('| %s | %s | %s | %d | %d | %d | %d | %s |' % (s, "today's" if bo == 'o' else 'new', v, t[0], t[1], t[2], t[3], ' '.join(t[4][:8]) + (' ...' if len(t[4]) > 8 else '')))
