# kcmp.py : for the skin-tone renders of each differing long-hair look: does the back view's shape depend on the skin tone (main / branch)?
# and, per look, does the branch differ from main on tones that share no colour with the hair?
import os, glob, json, collections, numpy as np
from PIL import Image
R = os.path.dirname(os.path.abspath(__file__)) + '/..'
ld = lambda p: np.asarray(Image.open(p).convert('RGBA')).astype(int)
tags = sorted(set(os.path.basename(f).rsplit('_s', 1)[0] for f in glob.glob(R + '/kbr/k*_3.png')))
dep = {'main': 0, 'br': 0}; allsame_diff = []; summary = []
for t in tags:
    for v in (3, 4):
        sh = {}
        for d in ('kmain', 'kbr'):
            al = [ld(f'{R}/{d}/{t}_s{s}_{v}.png') for s in range(7)]
            sh[d] = al
        # shape dependence: alpha of every tone vs tone 5 (skin 5 shares nothing with hair in earlier reviews)
        for d, key in (('kmain', 'main'), ('kbr', 'br')):
            ref = sh[d][5][..., 3] > 127
            bad = [s for s in range(7) if ((sh[d][s][..., 3] > 127) != ref).any()]
            if bad: dep[key] += 1; summary.append((key, t, v, bad))
        # main vs branch on each tone
        diffs = [int((sh['kmain'][s] != sh['kbr'][s]).any(2).sum()) for s in range(7)]
        allsame_diff.append((t, v, diffs))
print('looks x views with skin-dependent shape: main', dep['main'], 'branch', dep['br'])
for s in summary: print('  ', s)
nz = collections.Counter(tuple(int(x > 0) for x in d) for _, _, d in allsame_diff)
print('pattern of main!=branch per skin tone s0..s6:', nz.most_common())
