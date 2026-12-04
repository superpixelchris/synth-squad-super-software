#!/usr/bin/env python3
"""Review-6 compare: python3 cmp6.py MAIN_DIR BRANCH_DIR OUT.json [prefix]
Per picture pair (same name):
  diff     differing pixels (RGBA arrays, never getbbox), row range
  front    any difference in view 0 or 1
  hole     background enclosed in the branch (4-connected, not reaching the border) that main does not enclose
  pinch    background new in the branch with figure within 2 px above AND below in the column and within 2 px left AND right on the row
           (a notch or slit 1-3 px across, open or shut)
  line     outer-edge pixels of the branch that are lighter than an opaque 4-neighbour inside them by > 6 (not a line), where main had a line
           there or the pixel is new (lost outline)
  stray    opaque pixels new in the branch with at most one opaque 4-neighbour, or new 8-connected bits of at most 3 px apart from the figure
  bgnew    pixels main draws that the branch leaves empty
  fgnew    pixels the branch draws where main is empty
"""
import sys, os, json, numpy as np
from PIL import Image
from scipy import ndimage as ndi
N4 = ndi.generate_binary_structure(2, 1); N8 = ndi.generate_binary_structure(2, 2)
def load(p): return np.asarray(Image.open(p).convert('RGBA')).astype(np.int32)
def lum(a): return 0.3 * a[..., 0] + 0.59 * a[..., 1] + 0.11 * a[..., 2]
def enclosed(op):
    lab, _ = ndi.label(~op, structure=N4); b = set(np.unique(np.r_[lab[0], lab[-1], lab[:, 0], lab[:, -1]])) - {0}
    return (~op) & ~np.isin(lab, list(b))
def shift(m, dy, dx, fill=False):
    H, W = m.shape; o = np.full_like(m, fill); ys, yd = (slice(max(dy, 0), H), slice(0, H - max(dy, 0))) if dy >= 0 else (slice(0, H + dy), slice(-dy, H)); xs, xd = (slice(max(dx, 0), W), slice(0, W - max(dx, 0))) if dx >= 0 else (slice(0, W + dx), slice(-dx, W))
    o[ys, xs] = m[yd, xd]; return o   # o[y, x] = m[y - dy, x - dx]
def within(op, axis, k, sign):
    r = np.zeros_like(op)
    for j in range(1, k + 1): r |= shift(op, sign * j, 0) if axis == 0 else shift(op, 0, sign * j)
    return r
def notline(img, op):
    L = lum(img); ext = ~op & ~enclosed(op); r = np.zeros_like(op)
    for dy, dx in ((1, 0), (-1, 0), (0, 1), (0, -1)):
        outside = shift(ext, -dy, -dx, True)     # neighbour at (y+dy, x+dx) is exterior
        inside_op = shift(op, dy, dx); inside_L = shift(L, dy, dx, 1e9)   # opposite neighbour
        r |= op & outside & inside_op & (L > inside_L + 6)
    return r
def main():
    A, B, OUT = sys.argv[1:4]; pre = sys.argv[4] if len(sys.argv) > 4 else ''; res = []
    for n in sorted(os.listdir(B)):
        if not n.endswith('.png') or not n.startswith(pre) or not os.path.exists(os.path.join(A, n)): continue
        a, b = load(os.path.join(A, n)), load(os.path.join(B, n)); v = int(n[:-4].split('_')[-1])
        dm = (a != b).any(2); r = {'n': n, 'v': v, 'diff': int(dm.sum())}
        if not dm.any(): res.append(r); continue
        ys = np.nonzero(dm.any(1))[0]; r['rows'] = [int(ys.min()), int(ys.max())]
        oa, ob = a[..., 3] > 127, b[..., 3] > 127
        h = enclosed(ob) & ~enclosed(oa); r['hole'] = int(h.sum())
        lost = oa & ~ob; r['bgnew'] = int(lost.sum()); r['fgnew'] = int((ob & ~oa).sum())
        pin = lost & within(ob, 0, 2, 1) & within(ob, 0, 2, -1) & within(ob, 1, 2, 1) & within(ob, 1, 2, -1) & ~h; r['pinch'] = int(pin.sum())
        nlb, nla = notline(b, ob), notline(a, oa); ln = nlb & ~nla & ndi.binary_dilation(dm, iterations=1); r['line'] = int(ln.sum())
        new = ob & ~oa; nb = sum(shift(ob, dy, dx).astype(int) for dy, dx in ((1, 0), (-1, 0), (0, 1), (0, -1)))
        st = new & (nb <= 1); lab, k = ndi.label(ob, structure=N8)
        if k:
            sz = np.bincount(lab.ravel()); big = sz[1:].argmax() + 1
            for c in range(1, k + 1):
                if c != big and sz[c] <= 3 and (new & (lab == c)).any(): st |= (lab == c) & new
        r['stray'] = int(st.sum())
        for key, m in (('hole', h), ('pinch', pin), ('line', ln), ('stray', st)):
            if m.any(): r[key + '_px'] = [[int(y), int(x)] for y, x in zip(*np.nonzero(m))][:8]
        res.append(r)
    json.dump(res, open(OUT, 'w'), indent=0)
    d = [r for r in res if r['diff']]
    print('pictures', len(res), 'differ', len(d), 'front/3q-front differ', sum(1 for r in d if r['v'] in (0, 1)))
    for k in ('hole', 'pinch', 'line', 'stray', 'bgnew', 'fgnew'): print('  %-6s pictures %5d  px %6d' % (k, sum(1 for r in d if r.get(k)), sum(r.get(k, 0) for r in d)))
main()
