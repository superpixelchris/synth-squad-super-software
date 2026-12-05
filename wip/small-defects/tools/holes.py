"""Enclosed background holes in a render, with the pieces around each. Usage: python3 holes.py <dir> <prefix> [maxsize]
Reads <prefix>*.png (not *_own.png) and, where present, <name>_own.png / <name>_own.json (h.js owner maps)."""
import sys, glob, json, os, numpy as np
from PIL import Image
from collections import deque, Counter
D, PRE = sys.argv[1], sys.argv[2]; MAXS = int(sys.argv[3]) if len(sys.argv) > 3 else 40
def holes(A):
    H, W = A.shape; seen = np.zeros_like(A, bool); out = []
    for y0 in range(H):
        for x0 in range(W):
            if A[y0, x0] or seen[y0, x0]: continue
            q = deque([(y0, x0)]); seen[y0, x0] = True; comp = []; edge = False
            while q:
                y, x = q.popleft(); comp.append((y, x))
                for dy, dx in ((1, 0), (-1, 0), (0, 1), (0, -1)):
                    yy, xx = y + dy, x + dx
                    if yy < 0 or xx < 0 or yy >= H or xx >= W: edge = True; continue
                    if not A[yy, xx] and not seen[yy, xx]: seen[yy, xx] = True; q.append((yy, xx))
            if not edge: out.append(comp)
    return out
tot = 0
for f in sorted(glob.glob(os.path.join(D, PRE + '*.png'))):
    if f.endswith('_own.png'): continue
    im = np.array(Image.open(f).convert('RGBA')); A = im[..., 3] > 127
    of = f[:-4] + '_own.png'; own = names = None
    if os.path.exists(of): own = np.array(Image.open(of))[..., 0]; names = json.load(open(f[:-4] + '_own.json'))
    for comp in holes(A):
        if len(comp) > MAXS: continue
        ys = [c[0] for c in comp]; xs = [c[1] for c in comp]; nb = Counter()
        if own is not None:
            for y, x in comp:
                for dy, dx in ((1, 0), (-1, 0), (0, 1), (0, -1)):
                    o = own[y + dy, x + dx]
                    if o != 255: nb[names[o]] += 1
        tot += 1
        print(os.path.basename(f), 'hole n=%d x%d-%d y%d-%d' % (len(comp), min(xs) - 35, max(xs) - 35, min(ys) - 12, max(ys) - 12), dict(nb))
print('total', tot)
