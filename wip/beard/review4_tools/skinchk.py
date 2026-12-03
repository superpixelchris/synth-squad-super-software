#!/usr/bin/env python3
"""skinchk.py KM KB : per tag (rendered on skins 0-6), which skins differ main vs branch; whether the branch's shape depends on skin;
and for each differing skin, whether the branch there equals what MAIN draws on a skin where main==branch? (here: the branch's own
drawing on the other skins, compared on non-skin pixels: alpha and hair pixels)."""
import sys, os, re, numpy as np
from PIL import Image
KM, KB = sys.argv[1:3]
L = lambda p: np.asarray(Image.open(p).convert('RGBA')).astype(int)
tags = sorted({re.sub(r'__s\d_\d\.png$', '', f) for f in os.listdir(KB) if f.endswith('.png')})
for t in tags:
    for v in (3, 4):
        M = [L(f'{KM}/{t}__s{s}_{v}.png') for s in range(7)]; B = [L(f'{KB}/{t}__s{s}_{v}.png') for s in range(7)]
        dif = [s for s in range(7) if (M[s] != B[s]).any()]
        bshape = len({(B[s][..., 3] > 127).tobytes() for s in range(7)}) == 1
        mshape = len({(M[s][..., 3] > 127).tobytes() for s in range(7)}) == 1
        # for skins where main differs from branch: does main's shape there equal main's shape on the other skins?
        note = []
        for s in dif:
            others = [k for k in range(7) if k not in dif]
            if others:
                k = others[0]; same_alpha = ((B[s][..., 3] > 127) == (M[k][..., 3] > 127)).all()
                note.append(f's{s}:branch alpha==main s{k}:{same_alpha}')
        print(t, v, 'differ on skins', dif, 'branch shape skin-independent', bshape, 'main', mshape, ' '.join(note))
