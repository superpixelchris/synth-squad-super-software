"""Image-only scan of a battery: loose parts (figure pieces not joined to the rest) and small enclosed holes.
Usage: python3 scan.py <dir> <prefix> [meta.json ...]"""
import sys, glob, os, json, numpy as np
from PIL import Image
from scipy import ndimage as ndi
D, PRE = sys.argv[1], sys.argv[2]
meta = {}
for m in sys.argv[3:]: meta.update(json.load(open(m)))
E8 = np.ones((3, 3), int)
rows = []
for f in sorted(glob.glob(os.path.join(D, PRE + '*.png'))):
    if f.endswith('_own.png'): continue
    im = np.array(Image.open(f).convert('RGBA')); A = im[..., 3] > 127
    lab, n = ndi.label(A, E8); sizes = ndi.sum(A, lab, range(1, n + 1)) if n else []
    loose = [(int(s), ndi.find_objects((lab == i + 1).astype(int))[0]) for i, s in enumerate(sizes) if s < max(sizes)]
    hl, hn = ndi.label(~A); border = set(hl[0]) | set(hl[-1]) | set(hl[:, 0]) | set(hl[:, -1])
    holes = [(int((hl == i).sum()), ndi.find_objects((hl == i).astype(int))[0]) for i in range(1, hn + 1) if i not in border]
    small = [h for h in holes if h[0] <= 2]
    fmt = lambda L: ' '.join('%d@%d,%d' % (s, sl[1].start - 35, sl[0].start - 12) for s, sl in L)
    rows.append((os.path.basename(f)[:-4], loose, small))
    if loose: print(os.path.basename(f)[:-4], 'LOOSE', fmt(loose))
nl = sum(1 for r in rows if r[1]); ns = sum(len(r[2]) for r in rows); print('pictures', len(rows), 'with loose parts', nl, 'specks(1-2px holes)', ns)
