# python3 rvt/cmp.py <dirA> <dirB> [out.json]: per-image differences and defect counts (holes, strays, unlined edge) A vs B
import sys, os, json, numpy as np
from PIL import Image
from scipy import ndimage

def load(p): return np.asarray(Image.open(p).convert('RGBA')).astype(np.int32)

def metrics(a):
    op = a[..., 3] > 0
    # holes: clear areas enclosed by the figure, up to 6 px
    lab, n = ndimage.label(~op)
    holes = 0; hl = []
    if n:
        sizes = ndimage.sum(np.ones_like(lab), lab, range(1, n + 1))
        border = set(np.unique(np.concatenate([lab[0], lab[-1], lab[:, 0], lab[:, -1]])))
        for i, s in enumerate(sizes, 1):
            if i not in border and s <= 6:
                holes += 1; ys, xs = np.where(lab == i); hl.append((int(xs[0]), int(ys[0]), int(s)))
    # strays: opaque components of up to 3 px (8-connected)
    lab2, n2 = ndimage.label(op, structure=np.ones((3, 3)))
    strays = []
    if n2:
        sizes = ndimage.sum(np.ones_like(lab2), lab2, range(1, n2 + 1))
        for i, s in enumerate(sizes, 1):
            if s <= 3: ys, xs = np.where(lab2 == i); strays.append((int(xs[0]), int(ys[0]), int(s)))
    # unlined edge: an edge pixel lighter than the pixel just inside it
    lum = a[..., 0] * 299 + a[..., 1] * 587 + a[..., 2] * 114
    H, W = op.shape; unl = []
    for dy, dx in ((0, 1), (0, -1), (1, 0), (-1, 0)):
        for y in range(1, H - 1):
            for x in range(1, W - 1):
                pass
    P = np.pad(op, 2); L = np.pad(lum, 2)
    m = np.zeros_like(op)
    for dy, dx in ((0, 1), (0, -1), (1, 0), (-1, 0)):
        outside = ~P[2 + dy:2 + dy + H, 2 + dx:2 + dx + W]
        inside_op = P[2 - dy:2 - dy + H, 2 - dx:2 - dx + W]
        inside_l = L[2 - dy:2 - dy + H, 2 - dx:2 - dx + W]
        m |= op & outside & inside_op & (lum > inside_l + 20000)
    ys, xs = np.where(m)
    return holes, hl, strays, list(zip(xs.tolist(), ys.tolist()))

A, B = sys.argv[1], sys.argv[2]
names = sorted(f for f in os.listdir(A) if f.endswith('.png'))
res = []; missing = []
for f in names:
    if not os.path.exists(os.path.join(B, f)): missing.append(f); continue
    a, b = load(os.path.join(A, f)), load(os.path.join(B, f))
    d = (a != b).any(2)
    if not d.any(): continue
    ys, xs = np.where(d)
    ma, mb = metrics(a), metrics(b)
    res.append(dict(f=f, n=int(d.sum()), bbox=[int(xs.min()), int(ys.min()), int(xs.max()), int(ys.max())],
                    holes=[ma[0], mb[0]], holesB=[h for h in mb[1] if h not in ma[1]], strays=[len(ma[2]), len(mb[2])], straysB=[s for s in mb[2] if s not in ma[2]],
                    unl=[len(ma[3]), len(mb[3])], unlB=[u for u in mb[3] if u not in ma[3]]))
print(f'{A} vs {B}: {len(names)} images, {len(res)} differ, missing {len(missing)}')
tot = lambda k, i: sum(r[k][i] for r in res)
if res: print(' holes', tot('holes', 0), '->', tot('holes', 1), ' strays', tot('strays', 0), '->', tot('strays', 1), ' unlined', tot('unl', 0), '->', tot('unl', 1))
for r in res: print(' ', r['f'], r['n'], r['bbox'], 'holes', r['holes'], 'strays', r['strays'], 'unl', r['unl'], ('NEWHOLE ' + str(r['holesB'])) if r['holesB'] else '', ('NEWSTRAY ' + str(r['straysB'])) if r['straysB'] else '')
if len(sys.argv) > 3: json.dump(res, open(sys.argv[3], 'w'))
