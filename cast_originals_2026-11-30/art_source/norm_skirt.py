"""Skirts lit like the trousers: light over the left leg, mid over the right; thin fold lines kept on the lit side.
Usage: norm_skirt.py cat:i:bandrows ..."""
import sys; sys.path.insert(0, 'art')
from show import grid
from edit import setrows
for it in sys.argv[1:]:
    cat, i, band = it.split(':'); i = int(i); band = int(band)
    pal, g, x0, y0 = grid(cat, i); W = max(len(r) for r in g)
    xs = [x for r in g for x, ch in enumerate(r) if ch != '.']; c = (min(xs) + max(xs) + 1) // 2 + 1   # (the trousers' split sits just right of centre)
    rows = {}
    for y, r in enumerate(g):
        if y < band: continue
        r = list(r)
        for x, ch in enumerate(r):
            if ch not in 'mL': continue
            if x < c:
                if ch == 'm':
                    left = any(r[k] == 'L' for k in range(0, x)); right = any(r[k] == 'L' for k in range(x + 1, c))
                    if not (left and right): r[x] = 'L'
            else: r[x] = 'm'
        rows[y] = ''.join(r)
    setrows(cat, i, rows)
    print(it); [print('  ' + rows.get(y, g[y])) for y in range(len(g))]
