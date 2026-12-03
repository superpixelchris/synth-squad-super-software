import sys, glob, os, numpy as np
from PIL import Image
# band.py DIR TAG: for each back picture, finds hair-coloured rows sitting between nape skin and the collar: a row (centre columns 36..44)
# whose pixels are not skin, with skin above it (within 6 rows) and skin/collar below.
D, TAG = sys.argv[1], sys.argv[2]
SKIN = {(0xff, 0xbf, 0xa5), (0xef, 0x9e, 0x7b)}
res = {}
for f in sorted(glob.glob(f'{D}/{TAG}_*.png')):
    n = os.path.basename(f)[len(TAG) + 1:-4]
    if not (n.endswith('_b') or n.endswith('_qb')): continue
    A = np.array(Image.open(f).convert('RGBA'))
    band = []
    for x in range(34, 47):
        col = [tuple(A[y, x, :3]) if A[y, x, 3] > 200 else None for y in range(128)]
        # first collar (red top) row from top
        yc = next((y for y in range(20, 100) if col[y] in [(0xc5, 0x1d, 0x45), (0xe8, 0x3f, 0x41)]), None)
        if yc is None: continue
        # rows just above the collar: non-skin opaque rows below a skin row
        top = next(y for y in range(128) if col[y] is not None)
        hair = set(col[top:top + 4]) - SKIN - {None}
        seen_skin = False
        for y in range(yc - 12, yc):
            c = col[y]
            if c in SKIN: seen_skin = True
            elif c in hair and seen_skin: band.append(y)
    res[n] = sorted(set(band))
bad = {n: r for n, r in res.items() if r}
for n, r in sorted(bad.items()): print(n, r)
print(len(bad), 'of', len(res), 'back pictures show non-skin under nape skin')
