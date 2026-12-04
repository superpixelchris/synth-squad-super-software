#!/usr/bin/env python3
"""python3 pair6.py ORIG_BR ORIG_MAIN S3_BR S3_MAIN: for each flagged look re-rendered on skin 3: is the branch's shape on its own skin the same as on skin 3
(the shape does not depend on the skin), and is the branch on skin 3 hole-free where main on skin 3 is?"""
import sys, os, re, numpy as np
from PIL import Image
from scipy import ndimage as ndi
B, M, B3, M3 = sys.argv[1:5]
L = lambda p: np.asarray(Image.open(p).convert('RGBA'))[..., 3] > 127
def enc(op):
    lab, _ = ndi.label(~op); b = set(np.unique(np.r_[lab[0], lab[-1], lab[:, 0], lab[:, -1]])) - {0}; return (~op) & ~np.isin(lab, list(b))
same = dif = 0; out = []
for n in sorted(os.listdir(B3)):
    m = re.match(r'(.*)_S3_(\d)\.png$', n)
    if not m: continue
    o = m.group(1) + '_' + m.group(2) + '.png'
    if not os.path.exists(os.path.join(B, o)): continue
    b, b3, m3 = L(os.path.join(B, o)), L(os.path.join(B3, n)), L(os.path.join(M3, n))
    if (b == b3).all(): same += 1
    else:
        dif += 1; ys, xs = np.nonzero(b != b3); out.append((o, 'rows %d-%d cols %d-%d' % (ys.min(), ys.max(), xs.min(), xs.max())))
    nh = enc(b3) & ~enc(m3)
    if nh.any(): out.append((n, 'new hole vs main on skin 3', [list(map(int, p)) for p in zip(*np.nonzero(nh))][:4]))
print('flagged pictures re-rendered on skin 3:', same + dif, ' branch shape same on both skins:', same, ' differs:', dif)
for x in out: print(' ', *x)
