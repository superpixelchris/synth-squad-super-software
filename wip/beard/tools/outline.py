# outline.py MAIN_DIR NEW_DIR [MAIN_DIR NEW_DIR ...] : outline continuity and enclosed holes on back views (names ending _3.png / _4.png), main -> new.
# Outline lost: a pixel on main's outer edge (opaque, touching a clear pixel 4-way) that is main's darkest tone there (darker than every opaque
# 4-neighbour inside the figure) and is opaque but lighter in the new picture, or a pixel on the new picture's outer edge that is lighter than
# main's colour at the same place while main had its darkest edge tone there. Gap: clear pixels in a run of at most 2 rows with the figure
# directly above and below in the same column (a slit open to the side, which the hole count misses), new against main. Midgap: such a gap
# within 3 columns of the middle of the figure on the row below it (the head come away from the neck). Counted as hair outline lost when the new colour is one of the
# hair's colours (those of main's top 8 opaque rows, all hair from behind); otherwise it is the edge of what main grew there (the jaw block)
# now drawn as the neck or collar. Also: front views (_0/_1) that differ, new enclosed holes.
import os, sys, numpy as np
from PIL import Image
from collections import deque
lum = lambda a: a[..., 0] * 0.299 + a[..., 1] * 0.587 + a[..., 2] * 0.114
def edge(al):
    p = np.pad(al, 1); return al & ~(p[:-2, 1:-1] & p[2:, 1:-1] & p[1:-1, :-2] & p[1:-1, 2:])
def enclosed(al):
    bg = ~al; H, W = bg.shape; o = np.zeros_like(bg); q = deque([(y, x) for y in range(H) for x in (0, W - 1)] + [(y, x) for x in range(W) for y in (0, H - 1)])
    while q:
        y, x = q.popleft()
        if 0 <= y < H and 0 <= x < W and bg[y, x] and not o[y, x]: o[y, x] = 1; q.extend(((y + 1, x), (y - 1, x), (y, x + 1), (y, x - 1)))
    return bg & ~o
def vgap(al):
    H = al.shape[0]; g = np.zeros_like(al)
    for k in (1, 2):
        for y in range(1, H - k):
            run = ~al[y:y + k].any(0) & al[y - 1] & al[y + k]
            g[y:y + k] |= run
    return g
def darkest(a, al):
    # main's edge pixels in the darkest tone round them: no opaque 4-neighbour darker, and some opaque 4-neighbour lighter by more than 12 (the outline)
    L = lum(a); hi = np.pad(np.where(al, L, 1e9), 1, constant_values=1e9); lo = np.pad(np.where(al, L, -1), 1, constant_values=-1)
    nmin = np.minimum.reduce([hi[:-2, 1:-1], hi[2:, 1:-1], hi[1:-1, :-2], hi[1:-1, 2:]]); nmax = np.maximum.reduce([lo[:-2, 1:-1], lo[2:, 1:-1], lo[1:-1, :-2], lo[1:-1, 2:]])
    return edge(al) & (L <= nmin + 1) & (nmax > L + 12)
tot = {'pics': 0, 'differ': 0, 'front': 0, 'hole': 0, 'outline': 0, 'outline_hair': 0, 'gap': 0, 'midgap': 0}; hits = []
args = sys.argv[1:]
for A, B in zip(args[::2], args[1::2]):
    for f in sorted(os.listdir(B)):
        if not f.endswith('.png') or not os.path.exists(os.path.join(A, f)): continue
        a = np.asarray(Image.open(os.path.join(A, f)).convert('RGBA')).astype(float); b = np.asarray(Image.open(os.path.join(B, f)).convert('RGBA')).astype(float)
        tot['pics'] += 1; v = f.rsplit('_', 1)[1][:-4]
        if not (a != b).any(): continue
        tot['differ'] += 1
        if v in ('0', '1', 'f', 'q'): tot['front'] += 1; hits.append((B, f, 'FRONT', 0, [])); continue
        oa, ob = a[..., 3] > 127, b[..., 3] > 127
        nh = int((enclosed(ob) & ~enclosed(oa)).sum()); ng = int((vgap(ob) & ~vgap(oa)).sum())
        if ng: tot['gap'] += 1
        G = vgap(ob) & ~vgap(oa); nm = 0
        for y, x in zip(*np.nonzero(G)):
            yy = min(y + 1, ob.shape[0] - 1)
            while yy < ob.shape[0] - 1 and not ob[yy, x]: yy += 1
            xs = np.nonzero(ob[yy])[0]
            if len(xs) and abs(x - (xs[0] + xs[-1]) / 2) <= 3: nm += 1
        if nm: tot['midgap'] += 1; ng = -nm
        dk = darkest(a, oa); lost = dk & ob & (lum(b) - lum(a) > 12)
        if nh: tot['hole'] += 1
        ys = np.nonzero(oa.any(1))[0]; top = a[ys[0]:ys[0] + 8] if len(ys) else a[:0]; key = lambda q: (q[..., 0].astype(int) << 16) | (q[..., 1].astype(int) << 8) | q[..., 2].astype(int)
        hp = set(key(top)[top[..., 3] > 127].tolist()); kb = key(b); lh = lost & np.isin(kb, list(hp))
        if lost.any(): tot['outline'] += 1
        if lh.any(): tot['outline_hair'] += 1
        if nh or ng or lh.any(): hits.append((os.path.basename(B.rstrip('/')), f, 'hole %d gap %d outline' % (nh, ng), int(lh.sum()), [(int(y), int(x)) for y, x in zip(*np.nonzero(lh))][:4]))
print(tot)
for h in hits: print(h)
