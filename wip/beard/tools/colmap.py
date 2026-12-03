# colmap.py DIR : colour independence of the pictures themselves (not only their shape), on the reviewer's colour matrix of one build.
# For each hairstyle, size and back view, the picture with a colour pair that shares colours (s0h1, s2h3) must be the s1h2 picture with its
# colours swapped one for one: every s1h2 colour must map to a single colour at the same pixels. Pixels that break the mapping are counted
# (the minority colour of each s1h2 colour). Shape differences are counted too.
import os, sys, glob, collections, numpy as np
from PIL import Image
D = sys.argv[1]
ld = lambda p: np.asarray(Image.open(p).convert('RGBA')).astype(np.int64)
bad = []; n = 0
for f in sorted(glob.glob(os.path.join(D, 'dk_*_s1h2_[34].png'))):
    ref = ld(f)
    for pr in ['s0h1', 's2h3']:
        g = f.replace('_s1h2_', '_' + pr + '_')
        if not os.path.exists(g): continue
        n += 1; a = ld(g); ra = ref[..., 3] > 0; aa = a[..., 3] > 0; shape = int((ra != aa).sum()); both = ra & aa
        kr = (ref[..., 0] << 16 | ref[..., 1] << 8 | ref[..., 2])[both]; ka = (a[..., 0] << 16 | a[..., 1] << 8 | a[..., 2])[both]
        m = collections.defaultdict(collections.Counter)
        for x, y in zip(kr.tolist(), ka.tolist()): m[x][y] += 1
        brk = sum(sum(c.values()) - max(c.values()) for c in m.values())
        if brk or shape: bad.append((os.path.basename(g), shape, brk))
print('%d back-view pictures checked; %d not a one-for-one recolouring of s1h2' % (n, len(bad)))
for b in sorted(bad, key=lambda b: -(b[1] + b[2]))[:25]: print('   %s  shape %d px, colour %d px' % b)
