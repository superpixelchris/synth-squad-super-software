"""House style for two-legged sprites (thighs, calves): lit from the left.
Left leg: light fill, one mid column against its inner edge; mid kept only where it is a drawn line (light on both sides).
Right leg: mid fill (no highlights). Outlines, dark lines and coloured pixels stay. Usage: norm_legs.py cat:i ... (rewrites art/src)"""
import sys
sys.path.insert(0, 'art'); from show import grid
def split_col(g):
    W = max(len(r) for r in g); best = W // 2; bn = 1e9
    for x in range(int(W * 0.3), int(W * 0.7) + 1):
        n = sum(1 for r in g if x < len(r) and r[x] != '.'); s = n * 4 + abs(x - W / 2)
        if s < bn: bn = s; best = x
    return best
def norm(g):
    g = [list(r) for r in g]; W = max(len(r) for r in g); s = split_col(g)
    for r in g:
        # left leg: columns < s (the split column itself belongs to whichever side's outline it is)
        L = [x for x in range(min(s + 1, len(r))) if r[x] in 'mL']
        xs = [x for x in range(min(s + 1, len(r))) if r[x] != '.']
        if L:
            for x in L:
                if r[x] == 'm':
                    left = any(r[k] == 'L' for k in range(xs[0], x)) if xs else False
                    right = any(r[k] == 'L' for k in range(x + 1, (max(xs) + 1) if xs else x))
                    if not (left and right): r[x] = 'L'
            # inner edge: the last fill pixel before the leg's inner outline / gap
            last = max(L)
            if last + 1 < len(r) and r[last + 1] in '#.' : r[last] = 'm'
        for x in range(s + 1, len(r)):
            if r[x] == 'L': r[x] = 'm'
    return [''.join(r) for r in g]
if __name__ == '__main__':
    for it in sys.argv[1:]:
        cat, i = it.split(':'); path = f'art/src/{cat}_{i}.txt'; lines = open(path).read().splitlines()
        head = [l for l in lines if l.startswith('# ') or (len(l) > 1 and l[1] == '=' and ',' in l)]; body = [l for l in lines if l not in head]
        pal, g, x0, y0 = grid(cat, int(i)); n = norm(g)
        for k, row in enumerate(n): body[y0 + k] = body[y0 + k][:x0] + row + body[y0 + k][x0 + len(row):]
        open(path, 'w').write('\n'.join(head + body) + '\n')
        print('==', it); [print('  ' + a + '   ' + b) for a, b in zip(g, n)]
