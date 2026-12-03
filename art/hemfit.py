"""Fit a drawn top's hem to the hips (world space) and close its outline.
Usage: hemfit.py cat:i ox oy tL tR [keepR]   (world x = local x + ox, world y = local y + oy; rows from y=74 down span tL..tR;
rows above taper into it by at most 1px a row; keepR: the right side (a pregnant belly) is only ever widened, never trimmed)"""
import sys
sys.path.insert(0, 'art')
def load(p):
    L = open(p).read().splitlines(); hdr = [l for l in L if l.startswith('# ') or (len(l) > 1 and l[1] == '=' and ',' in l)]
    return hdr, [list(l) for l in L if l not in hdr]
def edges(r):
    xs = [x for x, c in enumerate(r) if c != '.']; return (xs[0], xs[-1]) if xs else None
def reshape(r, l, rr):
    e = edges(r); old = r[:]; a, b = e
    inner = [c for c in old[a + 1:b] if c not in '.#']; tone = max(set(inner), key=inner.count) if inner else 'm'
    lt = next((old[x] for x in range(a + 1, b) if old[x] not in '.#'), tone); rt = next((old[x] for x in range(b - 1, a, -1) if old[x] not in '.#'), tone)
    for x in range(len(r)): r[x] = '.'
    for x in range(l, rr + 1):
        if x in (l, rr): r[x] = '#'
        elif a < x < b: r[x] = old[x] if old[x] != '.' else tone
        else: r[x] = lt if x <= a else rt
    if l > a: pass
def run(item, ox, oy, tL, tR, keepR=False):
    cat, i = item.split(':'); p = f'art/src/{cat}_{i}.txt'; hdr, rows = load(p)
    E = {y: edges(r) for y, r in enumerate(rows) if edges(r)}
    ys = sorted(E); last = ys[-1]; want = {}
    for y in ys:
        if y + oy >= 74:
            l, r = E[y]; want[y] = [tL, max(r + ox, tR) if keepR else tR]
    for y in sorted([y for y in ys if y + oy < 74], reverse=True):
        l, r = [v + ox for v in E[y]]; bl, br = want.get(y + 1, (l, r))
        nl = min(max(l, bl - 1), bl + 1); nr = max(min(r, br + 1), br - 1)
        if keepR: nr = max(r, nr) if r > br else nr
        want[y] = [nl, nr]
    n = 0
    for y in ys:
        l, r = E[y]; wl, wr = want[y][0] - ox, want[y][1] - ox
        if (wl, wr) != (l, r): reshape(rows[y], wl, wr); n += 1
    # the bottom row is the hem line; every edge pixel is outline
    for x, c in enumerate(rows[last]):
        if c != '.': rows[last][x] = '#'
    H = len(rows)
    for y in range(H):
        for x in range(len(rows[y])):
            if rows[y][x] in '.#': continue
            nb = [(x + 1, y), (x - 1, y), (x, y + 1), (x, y - 1)]
            if any(not (0 <= yy < H and 0 <= xx < len(rows[yy])) or rows[yy][xx] == '.' for xx, yy in nb): rows[y][x] = '#'
    open(p, 'w').write('\n'.join(hdr + [''.join(r) for r in rows]) + '\n'); return n
if __name__ == '__main__':
    a = sys.argv[1:]; print(a[0], 'rows changed', run(a[0], int(a[1]), int(a[2]), int(a[3]), int(a[4]), len(a) > 5))
