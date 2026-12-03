"""Seam carving for pixel art: take out (or double) one pixel per row along a connected path of plain fill,
so drawn lines and details stay whole. Used for the body versions."""
INF = 10 ** 9
def energy(body, x, y):
    r = body[y]; c = r[x]
    if c == '.': return 0
    l = r[x - 1] if x > 0 else '.'; rr = r[x + 1] if x + 1 < len(r) else '.'
    plain = l == c and rr == c
    if c not in 'mL': return (0 if c == '#' else 10) if plain else 400   # (a run of outline or of one colour, like a waistband, can give a pixel; a line or detail can't)
    e = 0 if plain else 60                              # inside a plain run
    # don't thin a strip that has a dark line close on both sides (a placket, a narrow panel)
    if '#' in r[max(0, x - 2):x] and '#' in r[x + 1:x + 3]: e += 200
    return e
def find(body, a, b, q):
    """cheapest top-to-bottom path with x in [a, b], steps of at most one column; q: preferred column"""
    H = len(body); cost = [[INF] * (b + 1) for _ in range(H)]; back = [[0] * (b + 1) for _ in range(H)]
    for y in range(H):
        for x in range(a, b + 1):
            e = energy(body, x, y) + abs(x - q) * 2
            if y == 0: cost[y][x] = e; continue
            best, bx = INF, x
            for d in range(-(b - a), b - a + 1):
                px = x + d
                if not (a <= px <= b): continue
                # a sideways step shifts the pixels between the two columns in one row and not the other: only through plain fill
                lo, hi = min(px, x), max(px, x); jump = 2 * abs(d)
                for k in range(lo + 1, hi + (1 if abs(d) > 1 else 0)):
                    for yy in (y - 1, y):
                        ch = body[yy][k]
                        if ch != '.' and not (body[yy][k - 1] == ch and k + 1 < len(body[yy]) and body[yy][k + 1] == ch): jump += 100
                if cost[y - 1][px] + jump < best: best, bx = cost[y - 1][px] + jump, px
            cost[y][x] = best + e; back[y][x] = bx
    x = min(range(a, b + 1), key=lambda k: cost[H - 1][k]); path = [0] * H
    for y in range(H - 1, -1, -1): path[y] = x; x = back[y][x]
    return path, cost[H - 1][path[-1]]
def apply(body, path, side, n):
    """side 'L': pixels left of the path move right (n=+1 removes the path pixel) or left (n=-1 doubles it); side 'R' mirrored"""
    W = len(body[0]); out = []
    for y, r in enumerate(body):
        r = list(r); p = path[y]
        if n > 0:
            if side == 'L': row = ['.'] + r[:p] + r[p + 1:]
            else: row = r[:p] + r[p + 1:] + ['.']
        else:
            if side == 'L': row = r[1:p + 1] + [r[p]] + r[p + 1:]
            else: row = r[:p] + [r[p]] + r[p:-1]
        out.append(row[:W] + ['.'] * (W - len(row)))
    return out
