#!/usr/bin/env python3
"""python3 abs6.py MAIN BRANCH: over every back / 3/4-behind picture, enclosed background anywhere in the figure (not only new): pictures and pixels, each build;
and the same restricted to the rows from 6 above to 6 below where the head meets the collar (the first row where the figure widens by 6 or more below the head)"""
import sys, os, numpy as np
from PIL import Image
from scipy import ndimage as ndi
def enc(op):
    lab, _ = ndi.label(~op); b = set(np.unique(np.r_[lab[0], lab[-1], lab[:, 0], lab[:, -1]])) - {0}; return (~op) & ~np.isin(lab, list(b))
A, B = sys.argv[1:3]; st = {'main': [0, 0], 'br': [0, 0]}; only = {'main': [], 'br': []}
for n in sorted(os.listdir(B)):
    if not n.endswith('.png') or n[-5] not in '34' or not os.path.exists(os.path.join(A, n)) or n.startswith(('mm_', 'p')): continue
    for w, D in (('main', A), ('br', B)):
        e = enc(np.asarray(Image.open(os.path.join(D, n)))[..., 3] > 127)
        if e.any(): st[w][0] += 1; st[w][1] += int(e.sum()); only[w].append(n)
print('rest back pictures with any enclosed hole: main %d (%d px), branch %d (%d px)' % (*st['main'], *st['br']))
sb, sm = set(only['br']), set(only['main'])
print('holes in branch only:', len(sb - sm), sorted(sb - sm)[:20]); print('holes in main only:', len(sm - sb))
