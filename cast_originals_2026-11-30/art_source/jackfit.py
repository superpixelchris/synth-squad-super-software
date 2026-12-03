"""Jackets: close the outline all round, widen the outer edges over the hips (never trim, never fill the open front),
fill 1px holes. Usage: jackfit.py cat:i ox oy hL hR   (world = local + (ox, oy); hips span hL..hR from y=74)"""
import sys
from scipy import ndimage
import numpy as np
def run(item, ox, oy, hL, hR):
    cat, i = item.split(':'); p = f'art/src/{cat}_{i}.txt'; L = open(p).read().splitlines()
    hdr = [l for l in L if l.startswith('# ') or (len(l) > 1 and l[1] == '=' and ',' in l)]; rows = [list(l) for l in L if l not in hdr]
    W = max(len(r) for r in rows); rows = [r + ['.'] * (W - len(r)) for r in rows]; H = len(rows)
    ys = [y for y in range(H) if any(c != '.' for c in rows[y])]; last = ys[-1]
    def edges(y): xs = [x for x in range(W) if rows[y][x] != '.']; return xs[0], xs[-1]
    want = {}
    for y in ys:
        l, r = edges(y)
        if y + oy >= 74: want[y] = [min(l, hL - ox), max(r, hR - ox)]
    for y in sorted([y for y in ys if y + oy < 74], reverse=True):      # rows above a widened row step in by at most 1 a row (only while the widening carries on: the shoulders keep their shape)
        l, r = edges(y); want[y] = [l, r]
        if y + 1 in want:
            bl, br = want[y + 1]; ol, orr = edges(y + 1) if y + 1 in ys else (bl, br)
            if bl < ol: want[y][0] = min(l, bl + 1)
            if br > orr: want[y][1] = max(r, br - 1)
    n = 0
    for y in ys:
        l, r = edges(y); wl, wr = want[y]
        if wl < l:
            t = next((rows[y][x] for x in range(l + 1, W) if rows[y][x] not in '.#'), 'm')
            for x in range(wl, l + 1): rows[y][x] = t
            n += 1
        if wr > r:
            t = next((rows[y][x] for x in range(r - 1, -1, -1) if rows[y][x] not in '.#'), 'm')
            for x in range(r, wr + 1): rows[y][x] = t
            n += 1
    a = np.array([[c != '.' for c in r] for r in rows]); lab, k = ndimage.label(~a)
    border = set(lab[0]) | set(lab[-1]) | set(lab[:, 0]) | set(lab[:, -1])
    for j in range(1, k + 1):
        if j not in border and (lab == j).sum() == 1:
            y, x = np.argwhere(lab == j)[0]; rows[y][x] = '#'; n += 1
    for x in range(W):                                                   # the bottom row of each column is the hem line
        col = [y for y in range(H) if rows[y][x] != '.']
    for y in range(H):
        for x in range(W):
            if rows[y][x] not in 'mL': continue
            if any(not (0 <= yy < H and 0 <= xx < W) or rows[yy][xx] == '.' for xx, yy in ((x + 1, y), (x - 1, y), (x, y + 1), (x, y - 1))): rows[y][x] = '#'
    open(p, 'w').write('\n'.join(hdr + [''.join(r).rstrip('.') .ljust(len(''.join(r)), '.') for r in rows]) + '\n'); return n
if __name__ == '__main__':
    a = sys.argv[1:]; print(a[0], 'changes', run(a[0], int(a[1]), int(a[2]), int(a[3]), int(a[4])))
