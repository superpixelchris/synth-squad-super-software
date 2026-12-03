#!/usr/bin/env python3
"""Review-4 compare: python3 cmp4.py A_DIR B_DIR OUT.json
Per picture pair (same name): differing pixels and rows; front-view differences; new enclosed holes;
outline loss on the outer edge; new light outer edge; new isolated dark specks; lost opaque; lost hair colour."""
import sys, os, json, numpy as np
from PIL import Image
from collections import deque

def load(p): return np.asarray(Image.open(p).convert('RGBA')).astype(np.int32)
def lum(c): return 0.3*c[...,0]+0.59*c[...,1]+0.11*c[...,2]

def exterior(op):
    H, W = op.shape; ext = np.zeros_like(op, bool); q = deque()
    for y in range(H):
        for x in (0, W-1):
            if not op[y, x] and not ext[y, x]: ext[y, x] = True; q.append((y, x))
    for x in range(W):
        for y in (0, H-1):
            if not op[y, x] and not ext[y, x]: ext[y, x] = True; q.append((y, x))
    while q:
        y, x = q.popleft()
        for dy, dx in ((1,0),(-1,0),(0,1),(0,-1)):
            Y, X = y+dy, x+dx
            if 0 <= Y < H and 0 <= X < W and not op[Y, X] and not ext[Y, X]: ext[Y, X] = True; q.append((Y, X))
    return ext

def edge_info(img):
    """outer-edge pixels and whether each is a line pixel: darker than the pixel inward of it (or as dark as the darkest of its 3x3)."""
    op = img[..., 3] > 127; ext = exterior(op); L = lum(img); H, W = op.shape
    edge = np.zeros_like(op); light = np.zeros_like(op)
    for y in range(H):
        for x in range(W):
            if not op[y, x]: continue
            dirs = [(dy, dx) for dy, dx in ((1,0),(-1,0),(0,1),(0,-1)) if not (0 <= y+dy < H and 0 <= x+dx < W) or ext[y+dy, x+dx]]
            if not dirs: continue
            edge[y, x] = True
            ok = False
            for dy, dx in dirs:
                Y, X = y-dy, x-dx
                if not (0 <= Y < H and 0 <= X < W) or not op[Y, X] or L[y, x] < L[Y, X] - 4: ok = True
            nb = [L[Y, X] for Y in range(max(0, y-1), min(H, y+2)) for X in range(max(0, x-1), min(W, x+2)) if op[Y, X]]
            if L[y, x] <= min(nb) + 1: ok = True
            if not ok: light[y, x] = True
    return op, ext, edge, light

def specks(img, op):
    """dark pixels with no 8-neighbour of the same colour, inside the figure (all 4 neighbours opaque), lighter neighbours all round"""
    L = lum(img); H, W = op.shape; s = np.zeros_like(op)
    for y in range(1, H-1):
        for x in range(1, W-1):
            if not op[y, x] or not (op[y-1, x] and op[y+1, x] and op[y, x-1] and op[y, x+1]): continue
            n = img[y-1:y+2, x-1:x+2, :3].reshape(9, 3); same = (n == img[y, x, :3]).all(1).sum() - 1
            if same: continue
            nl = [L[Y, X] for Y in range(y-1, y+2) for X in range(x-1, x+2) if (Y, X) != (y, x) and op[Y, X]]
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
        if v in (3, 4):
            opa, exa, eda, lia = edge_info(a); opb, exb, edb, lib = edge_info(b)
            near = dm.copy()
            for _ in range(2): near = near | np.roll(near, 1, 0) | np.roll(near, -1, 0) | np.roll(near, 1, 1) | np.roll(near, -1, 1)
            hol_a = opa | exa; hol_b = opb | exb
            newhole = (~hol_b) & hol_a
            r['holes'] = int(newhole.sum())
            if r['holes']: r['hole_px'] = [[int(y), int(x)] for y, x in zip(*np.nonzero(newhole))][:12]
            # outline lost: main has a line pixel on its outer edge, the branch has a light (non-line) outer edge there or nearby
            lost = lib & near & ~lia
            r['light_edge'] = int(lost.sum())
            if r['light_edge']: r['light_px'] = [[int(y), int(x)] for y, x in zip(*np.nonzero(lost))][:12]
            sa, sb = specks(a, opa), specks(b, opb); ns = sb & ~sa & dm
            r['specks'] = int(ns.sum())
            if r['specks']: r['speck_px'] = [[int(y), int(x)] for y, x in zip(*np.nonzero(ns))][:8]
            r['lost_opaque'] = int((opa & ~opb).sum()); r['new_opaque'] = int((opb & ~opa).sum())
            # hair colours: colours of the top 5 opaque rows of the figure in main (crown) -- approximate
            top = np.nonzero(opa.any(1))[0][0]; crown = a[top:top+5][opa[top:top+5]][:, :3]
            hc = {tuple(c) for c in crown}
            ina = np.array([[tuple(a[y, x, :3]) in hc and opa[y, x] for x in range(a.shape[1])] for y in range(a.shape[0])])
            inb = np.array([[tuple(b[y, x, :3]) in hc and opb[y, x] for x in range(b.shape[1])] for y in range(b.shape[0])])
            r['hair_lost'] = int((ina & ~inb & dm).sum()); r['hair_gain'] = int((inb & ~ina & dm).sum())
        res.append(r)
    json.dump(res, open(OUT, 'w'), indent=0)
    d = [r for r in res if r['diff']]
    print('pictures', len(res), 'differ', len(d), 'front/3q-front differ', sum(1 for r in d if r['v'] in (0, 1)))
    for k in ('holes', 'light_edge', 'specks'): print(k, 'pictures', sum(1 for r in d if r.get(k)), 'px', sum(r.get(k, 0) for r in d))
main()
