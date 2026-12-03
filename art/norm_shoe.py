"""Shoes in the house style: dark outline all round the shape, light upper, the lit edge (highlight) just under the
top outline toward the toe, mid for darker leather (a two-tone part) and the shadow along the sole at the heel.
Usage: norm_shoe.py i ... (toe on the left, as all the shoes face)"""
import sys; sys.path.insert(0, 'art')
from show import grid
from edit import setrows
def run(i):
    pal, g, x0, y0 = grid('shoe', i); H = len(g); W = max(len(r) for r in g); g = [r.ljust(W, '.') for r in g]
    on = lambda x, y: 0 <= x < W and 0 <= y < H and g[y][x] != '.'
    out = [list(r) for r in g]
    xs = [x for r in g for x, ch in enumerate(r) if ch != '.']; L0, R0 = min(xs), max(xs)
    for y in range(H):
        for x in range(W):
            ch = g[y][x]
            if ch == '.': continue
            edge = not (on(x - 1, y) and on(x + 1, y) and on(x, y - 1) and on(x, y + 1))
            if ch not in '#mLA' : continue                # a coloured part (a sole, a stripe): as drawn
            if edge: out[y][x] = '#'; continue
            # interior: dark leather stays mid, everything else is the light upper
            out[y][x] = 'm' if ch == '#' else 'L'
    # the lit edge: the first interior pixel under the top outline, over the front 60% of the shoe
    for x in range(W):
        if x > L0 + (R0 - L0) * 0.35: break
        for y in range(H):
            if out[y][x] == '#' and y + 1 < H and out[y + 1][x] == 'L': out[y + 1][x] = 'A'; break
            if out[y][x] not in '#.': break
    # the shadow along the sole at the heel: the lowest interior row, back half
    for x in range(int(L0 + (R0 - L0) * 0.6), W):
        if sum(1 for y in range(H) if out[y][x] in 'LAm') < 3: continue     # (a low shoe has no room for it)
        for y in range(H - 1, -1, -1):
            if out[y][x] in 'L': out[y][x] = 'm'; break
            if out[y][x] not in '#.': break
    rows = {y: ''.join(r) for y, r in enumerate(out)}
    setrows('shoe', i, rows)
    print('== shoe', i); [print('  ' + a + '   ' + rows[y]) for y, a in enumerate(g)]
for a in sys.argv[1:]: run(int(a))
