# colind.py DIR_MAIN DIR_NEW : the reviewer's colour matrix (review_tools/dk2.js; names dk_<head>_<hair>_<size>_s<skin>h<hair>_<view>.png).
# 1. Lost hair by colour: in the new build the figure's shape (alpha) must not depend on the skin/hair colours. For each hairstyle, size and view,
#    every tone pair's alpha must equal the alpha of the pair s1h2 (skin and hair share no colour). Any difference is a pixel lost or kept by colour.
# 2. Enclosed background holes: clear pixels not reachable from the picture's border, new compared with main (back views).
# 3. Front views identical to main.
import os, sys, glob, collections, numpy as np
from PIL import Image
from collections import deque
M, N = sys.argv[1], sys.argv[2]
def outside(al):
    h, w = al.shape; o = np.zeros_like(al, bool); q = deque([(y, x) for x in range(w) for y in (0, h - 1)] + [(y, x) for y in range(h) for x in (0, w - 1)])
    while q:
        y, x = q.popleft()
        if y < 0 or x < 0 or y >= h or x >= w or o[y, x] or al[y, x]: continue
        o[y, x] = True; q.extend(((y + 1, x), (y - 1, x), (y, x + 1), (y, x - 1)))
    return o
ld = lambda p: np.asarray(Image.open(p).convert('RGBA')).astype(int)
groups = collections.defaultdict(dict)
for f in sorted(glob.glob(os.path.join(N, 'dk_*.png'))):
    b = os.path.basename(f)[:-4]; p = b.split('_'); pair = p[-2]; key = '_'.join(p[:-2] + [p[-1]]); groups[key][pair] = b
dep = []; holes = []; frontdiff = []; changed = 0; total = 0
for key, prs in sorted(groups.items()):
    v = key[-1]
    for pair, b in prs.items():
        total += 1; a = ld(os.path.join(M, b + '.png')); n = ld(os.path.join(N, b + '.png'))
        if (a != n).any(): changed += 1
        if v == '1':
            if (a != n).any(): frontdiff.append(b)
            continue
        ea = (a[..., 3] == 0) & ~outside(a[..., 3] > 0); en = (n[..., 3] == 0) & ~outside(n[..., 3] > 0); nh = int((en & ~ea).sum())
        if nh: holes.append((b, nh))
    if v != '1' and 's1h2' in prs:
        ref = ld(os.path.join(N, prs['s1h2'] + '.png'))[..., 3] > 0
        for pair, b in prs.items():
            al = ld(os.path.join(N, b + '.png'))[..., 3] > 0; d = int((al != ref).sum())
            if d: dep.append((b, d))
print('%d pictures, %d differ from main' % (total, changed))
print('front views differing from main:', len(frontdiff), frontdiff[:5])
print('new enclosed background holes (back views):', len(holes), holes[:10])
print('shape depends on colour (alpha differs from the s1h2 pair), back views:', len(dep), dep[:10])
