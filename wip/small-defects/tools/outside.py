"""Owner-map detectors at rest. Usage: python3 outside.py <dir> <prefix>
vest: a jacket pixel on the figure's outer edge in its row, with an arm or sleeve pixel just inside it (a jacket edge outside a sleeve).
skin: body skin pieces (torso, hips, uarm, larm, thighs, calves, foot, neck) next to background on one side and a garment of another kind on the other, 1-2 px wide in the row."""
import sys, glob, os, json, numpy as np
from PIL import Image
D, PRE = sys.argv[1], sys.argv[2]
for f in sorted(glob.glob(os.path.join(D, PRE + '*_own.png'))):
    own = np.array(Image.open(f))[..., 0]; names = json.load(open(f[:-4] + '.json')); H, W = own.shape
    nm = lambda o: names[o] if o != 255 and o < len(names) else ''
    hits = {}
    for y in range(H):
        xs = np.nonzero(own[y] != 255)[0]
        if not len(xs): continue
        for x, d in ((xs[0], 1), (xs[-1], -1)):
            run = []; X = x
            while 0 <= X < W and own[y, X] != 255 and nm(own[y, X]) == nm(own[y, x]): run.append(X); X += d
            a = nm(own[y, x]); b = nm(own[y, X]) if 0 <= X < W else ''
            if a.startswith('jkt') and len(run) <= 3 and any(t in b for t in ('sleeve', 'uarm', 'larm')): hits.setdefault('jacket outside ' + b, []).append((int(x) - 35, y - 12))
            if a.split('+')[0] in ('torso', 'hips', 'thighsL', 'thighsR', 'calvesL', 'calvesR') and len(run) <= 2 and b and not b.startswith(a[:5]): hits.setdefault(a + ' sliver outside ' + b, []).append((int(x) - 35, y - 12))
    for k, v in hits.items(): print(os.path.basename(f)[:-8], k, len(v), v[:6])
