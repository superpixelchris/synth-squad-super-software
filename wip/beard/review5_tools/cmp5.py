#!/usr/bin/env python3
"""Review-5 compare: python3 cmp5.py MAIN_DIR BRANCH_DIR OUT.json
For every picture pair with the same name:
  diff      differing pixels, row range
  front     differences in front / 3/4 front (views 0, 1)
  holes     background pixels the branch encloses inside the figure that main did not
  slit      background pixels new in the branch (opaque in main) with figure on both sides within 8 px on the row
            and above and below within 4 rows: an open notch or slit between head and collar (catches open gaps too)
  bgnew     every pixel that main draws and the branch leaves empty (count), and its row range
  stray     opaque pixels new in the branch that hang on by at most one 4-neighbour, or a new piece not joined to the figure
  edge      outer-edge pixels of the branch that are not a line (lighter than the pixel inside them) where main had a line pixel
  speck     dark pixels new in the branch with no neighbour of their colour, lighter all round, inside the figure
"""
import sys, os, json, numpy as np
from PIL import Image
from scipy import ndimage as ndi

def load(p): return np.asarray(Image.open(p).convert('RGBA')).astype(np.int32)
def lum(a): return 0.3 * a[..., 0] + 0.59 * a[..., 1] + 0.11 * a[..., 2]
N4 = np.array([[0, 1, 0], [1, 1, 1], [0, 1, 0]])

def exterior(op):
    lab, _ = ndi.label(~op, structure=N4)
    border = set(np.unique(np.concatenate([lab[0], lab[-1], lab[:, 0], lab[:, -1]]))) - {0}
    return np.isin(lab, list(border))

def near_any(m, dx, dy):
    """for each pixel: any m within dx left AND within dx right on its row, any within dy above AND below"""
    H, W = m.shape; L = np.zeros_like(m); R = np.zeros_like(m); U = np.zeros_like(m); D = np.zeros_like(m)
    for k in range(1, dx + 1):
        L[:, k:] |= m[:, :-k]; R[:, :-k] |= m[:, k:]
    for k in range(1, dy + 1):
        U[k:, :] |= m[:-k, :]; D[:-k, :] |= m[k:, :]
    return L & R & U & D

def edge_line(img, op, ext):
    """outer-edge pixels, and which of them are not a line (lighter than the opaque pixel inside them)"""
    L = lum(img); H, W = op.shape
    pad = np.pad(ext, 1, constant_values=True); padL = np.pad(L, 1, constant_values=1e9); padO = np.pad(op, 1, constant_values=False)
    edge = np.zeros_like(op); notline = np.zeros_like(op)
    for dy, dx in ((1, 0), (-1, 0), (0, 1), (0, -1)):
        out = pad[1 + dy:H + 1 + dy, 1 + dx:W + 1 + dx] & op
        inO = padO[1 - dy:H + 1 - dy, 1 - dx:W + 1 - dx]; inL = padL[1 - dy:H + 1 - dy, 1 - dx:W + 1 - dx]
        edge |= out
        notline |= out & inO & (L > inL + 4)
    return edge, notline & edge

def specks(img, op):
    L = lum(img); H, W = op.shape; s = np.zeros_like(op)
    ys, xs = np.nonzero(op[1:-1, 1:-1]);
    for y, x in zip(ys + 1, xs + 1):
        if not (op[y - 1, x] and op[y + 1, x] and op[y, x - 1] and op[y, x + 1]): continue
        n = img[y - 1:y + 2, x - 1:x + 2, :3].reshape(9, 3)
        if (n == img[y, x, :3]).all(1).sum() > 1: continue
        nl = [L[Y, X] for Y in range(y - 1, y + 2) for X in range(x - 1, x + 2) if (Y, X) != (y, x) and op[Y, X]]
        if nl and L[y, x] < min(nl) - 10: s[y, x] = True
    return s

def main():
    A, B, OUT = sys.argv[1:4]; res = []
    for n in sorted(os.listdir(B)):
        if not n.endswith('.png') or not os.path.exists(os.path.join(A, n)): continue
        a, b = load(os.path.join(A, n)), load(os.path.join(B, n)); v = int(n[:-4].split('_')[-1])
        dm = (a != b).any(2)
        if not dm.any(): res.append({'n': n, 'v': v, 'diff': 0}); continue
        ys = np.nonzero(dm.any(1))[0]
        r = {'n': n, 'v': v, 'diff': int(dm.sum()), 'rows': [int(ys.min()), int(ys.max())]}
        opa, opb = a[..., 3] > 127, b[..., 3] > 127
        exa, exb = exterior(opa), exterior(opb)
        nh = (~opb & ~exb) & (opa | exa); r['holes'] = int(nh.sum())
        if r['holes']: r['hole_px'] = [[int(y), int(x)] for y, x in zip(*np.nonzero(nh))][:10]
        lost = opa & ~opb; r['bgnew'] = int(lost.sum())
        if r['bgnew']: yy = np.nonzero(lost.any(1))[0]; r['bg_rows'] = [int(yy.min()), int(yy.max())]
        # vgap: background the branch opens in a slit at most 2 rows tall, with figure straight above and below in the same column (a row cut through the neck or nape)
        tr = ~opb; up1 = np.zeros_like(opb); dn1 = np.zeros_like(opb); dn2 = np.zeros_like(opb); up2 = np.zeros_like(opb)
        up1[1:] = opb[:-1]; dn1[:-1] = opb[1:]; dn2[:-2] = opb[2:]; up2[2:] = opb[:-2]; tu = np.zeros_like(opb); td = np.zeros_like(opb); tu[1:] = tr[:-1]; td[:-1] = tr[1:]
        vg = lost & ~nh & ((up1 & dn1) | (up1 & td & dn2) | (tu & up2 & dn1)); r['vgap'] = int(vg.sum())
        if r['vgap']: r['vgap_px'] = [[int(y), int(x)] for y, x in zip(*np.nonzero(vg))][:10]
        # sever: a row the branch opens straight through the neck: at the middle of the figure (the middle of the run below), background with figure above and within 2 rows below
        sv = []
        for y in sorted(set(np.nonzero(lost)[0].tolist())):
            if y < 1 or y > 125: continue
            xs = np.nonzero(opb[y + 1])[0] if opb[y + 1].any() else np.nonzero(opb[min(127, y + 2)])[0]
            if not len(xs): continue
            ys_ = np.nonzero(opb[y - 1])[0]
            if not len(ys_): continue
            cx = int(round((ys_.min() + ys_.max()) / 2))
            for x in (cx - 1, cx, cx + 1):
                if not opb[y, x] and opa[y, x] and opb[y - 1, x] and (opb[y + 1, x] or opb[min(127, y + 2), x]): sv.append([y, x]); break
        r['sever'] = len(sv)
        if sv: r['sever_px'] = sv[:6]
        sl = lost & near_any(opb, 8, 4) & ~nh; r['slit'] = int(sl.sum())
        if r['slit']: r['slit_px'] = [[int(y), int(x)] for y, x in zip(*np.nonzero(sl))][:10]
        newop = opb & ~opa
        nb = ndi.convolve(opb.astype(int), N4, mode='constant') - 1
        st = newop & (nb <= 1)
        lab, k = ndi.label(opb, structure=N4); big = np.bincount(lab.ravel())[1:].argmax() + 1 if k else 0
        st |= newop & (lab != big)
        r['stray'] = int(st.sum())
        if r['stray']: r['stray_px'] = [[int(y), int(x)] for y, x in zip(*np.nonzero(st))][:10]
        ea, la = edge_line(a, opa, exa); eb, lb = edge_line(b, opb, exb)
        near = ndi.binary_dilation(dm, iterations=2)
        e = lb & near & ~la & dm; r['edge'] = int(e.sum())
        if r['edge']: r['edge_px'] = [[int(y), int(x)] for y, x in zip(*np.nonzero(e))][:10]
        sp = specks(b, opb) & ~specks(a, opa) & dm; r['speck'] = int(sp.sum())
        if r['speck']: r['speck_px'] = [[int(y), int(x)] for y, x in zip(*np.nonzero(sp))][:10]
        res.append(r)
    json.dump(res, open(OUT, 'w'), indent=0)
    d = [r for r in res if r['diff']]
    print('pictures', len(res), 'differ', len(d), 'front/3q-front differ', sum(1 for r in d if r['v'] in (0, 1)))
    for k in ('holes', 'sever', 'vgap', 'slit', 'stray', 'edge', 'speck', 'bgnew'): print(' ', k, 'pictures', sum(1 for r in d if r.get(k)), 'px', sum(r.get(k, 0) for r in d))
main()
