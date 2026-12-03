"""Body versions for the lower body, as drawn pieces (art/src/<cat>_<kind>_<i>.txt), made from the regular piece:
  hips/skirt thin: 1px narrower each side; big: 1px wider each side (a plain column in each half taken out / doubled,
  so the fly and the outline stay as drawn). thighs big: each leg 1px wider on its outer side (inner edges stay).
Usage: python3 art/bodylegs.py [cat:i ...]   (default: every hips/thighs/skirt)"""
import sys, os, shutil
sys.path.insert(0, 'art')
from show import grid
def load(cat, i):
    lines = open(f'art/src/{cat}_{i}.txt').read().splitlines()
    head = [l for l in lines if l.startswith('# ') or (len(l) > 1 and l[1] == '=' and ',' in l)]
    body = [list(l) for l in lines if l not in head]
    return head, body
def save(cat, i, head, body):
    open(f'art/src/{cat}_{i}.txt', 'w').write('\n'.join(head + [''.join(r) for r in body]) + '\n')
def busy(body, c):
    n = 0
    for r in body:
        if c >= len(r) or r[c] == '.': continue
        if c > 0 and r[c - 1] != r[c]: n += 1
        if c + 1 < len(r) and r[c + 1] != r[c]: n += 1
        if r[c] not in '#mL': n += 50          # (never through a coloured detail: a buckle, a hole)
    # (nor inside a narrow strip between two drawn lines, like a fly placket: a column hemmed in by dark lines row after row)
    hem = sum(1 for r in body if c < len(r) - 1 and r[c] in 'mL' and '#' in (r[c - 1], r[c + 1]) and any(ch == '#' for ch in r[max(0, c - 3):c - 1] + r[c + 2:c + 4]))
    return n + 3 * hem
def bbox(body):
    xs = [x for r in body for x, ch in enumerate(r) if ch != '.']; return min(xs), max(xs)
def pick(body, a, b, q):
    best, bs = None, 1e9
    for c in range(int(a + 0.999), int(b) + 1):
        s = busy(body, c) * 4 + abs(c - q)
        if s < bs: bs, best = s, c
    return best
def col(body, c): return [r[c] if c < len(r) else '.' for r in body]
from seam import find, apply as seam_apply
def halves(body, n):
    """n = +1: one pixel per row taken out of each half (narrower by 1 each side); n = -1: doubled (wider)."""
    x0, x1 = bbox(body); mid = (x0 + x1) / 2
    pl, _ = find(body, x0 + 1, int(mid), (x0 + mid) / 2); out = seam_apply(body, pl, 'L', n)
    pr, _ = find(out, int(mid) + 1, x1 - 1, (mid + x1) / 2); out = seam_apply(out, pr, 'R', n)
    return out, (pl[0], pr[0])
def halves_cols(body, n):
    """n > 0: narrower by n each side; n < 0: wider by -n each side. Returns the new body (same width; the cell has room)."""
    x0, x1 = bbox(body); mid = (x0 + x1) / 2
    cl = pick(body, x0 + 3, mid - 2, (x0 + mid) / 2); cr = pick(body, mid + 2, x1 - 3, (mid + x1) / 2)
    W = len(body[0]); out = [['.'] * W for _ in body]
    def cp(sx, dx):
        if 0 <= dx < W:
            for y, r in enumerate(body): out[y][dx] = r[sx]
    if n >= 0:                                      # (the chosen plain columns themselves go)
        for x in range(cl + 1, cr): cp(x, x)
        for x in range(0, cl): cp(x, x + 1)
        for x in range(cr + 1, W): cp(x, x - 1)
        assert n == 1
    else:
        for x in range(cl, cr + 1): cp(x, x)
        m = -n
        for x in range(0, cl): cp(x, x - m)
        for k in range(m): cp(cl, cl - 1 - k)
        for x in range(cr + 1, W): cp(x, x + m)
        for k in range(m): cp(cr, cr + 1 + k)
    return out, (cl, cr)
def split(body):
    x0, x1 = bbox(body); W = x1 - x0 + 1; best, bn = None, 1e9
    for x in range(x0 + int(W * 0.3), x0 + int(W * 0.7) + 1):
        n = sum(1 for r in body if r[x] != '.'); s = n * 4 + abs(x - (x0 + x1) / 2)
        if s < bn: bn, best = s, x
    return best
def thighs_big(body):
    x0, x1 = bbox(body); s = split(body)
    pl, _ = find(body, x0 + 2, s - 3, (x0 + s) / 2); out = seam_apply(body, pl, 'L', -1)
    pr, _ = find(out, s + 2, x1 - 2, (s + x1) / 2); out = seam_apply(out, pr, 'R', -1)
    return out, (pl[0], pr[0])
def close_inner(body):
    """big thighs stay put while the calves move out a pixel: the two rounded bottom rows get an outline on their inner sides"""
    rows = [y for y, r in enumerate(body) if any(ch != '.' for ch in r)]
    x0, x1 = bbox(body); mid = (x0 + x1) / 2
    for y in rows[-2:]:
        r = body[y]
        # the inner side steps out a pixel to meet the calf (which moves out a pixel on a big body), then is outlined
        inner = [x for x in range(1, len(r) - 1) if r[x] != '.' and ((x < mid and r[x + 1] == '.') or (x > mid and r[x - 1] == '.'))]
        for x in inner: r[x] = '.'
        for x in range(1, len(r) - 1):                # (outlined; where that lands over the calf, the knee clean-up shows the calf instead)
            if r[x] in 'mL' and ((x < mid and r[x + 1] == '.') or (x > mid and r[x - 1] == '.')): r[x] = '#'
    return body
def thighs_big_cols(body):
    x0, x1 = bbox(body); s = split(body)          # the gap column (left leg < s <= right leg, roughly)
    cl = pick(body, x0 + 2, s - 3, (x0 + s) / 2); cr = pick(body, s + 3, x1 - 2, (s + x1) / 2)
    W = len(body[0]); out = [['.'] * W for _ in body]
    def cp(sx, dx):
        if 0 <= dx < W:
            for y, r in enumerate(body): out[y][dx] = r[sx]
    for x in range(cl, cr + 1): cp(x, x)
    for x in range(0, cl): cp(x, x - 1)
    cp(cl, cl - 1)                                  # (the left leg's plain column doubled: its outer side moves out)
    for x in range(cr + 1, W): cp(x, x + 1)
    cp(cr, cr + 1)
    return out, (cl, cr)
FIXES = {('skirt_thin', 0): {5: '.......#mL#mL#mL#mmL#mL#mm#.........'}, ('skirt_big', 0): {5: '.....#mL#mL#mmmL#mmL#mmmL#mm#.......'},
         ('skirt_thin', 2): {15: '.......###Lm#LLLLLmmmmmmmmm#........'}}   # rows redrawn by hand (cell rows)
KINDS = {'hips': [('thin', 1), ('big', -1)], 'skirt': [('thin', 1), ('big', -1)], 'thighs': [('big', None)], 'calves': [('big', None)]}
if __name__ == '__main__':
    items = sys.argv[1:] or [f'{c}:{i}' for c in ('hips', 'thighs', 'calves') for i in (0, 3, 6, 8, 9, 15)] + [f'skirt:{i}' for i in range(4)]   # (the others are the modular trousers' own drawing: captured from it)
    for it in items:
        cat, i = it.split(':'); i = int(i)
        if not os.path.exists(f'art/src/{cat}_{i}.txt'): continue
        head, body = load(cat, i)
        if not any(ch != '.' for r in body for ch in r): continue
        for kind, n in KINDS[cat]:
            nb, seam = thighs_big(body) if cat in ('thighs', 'calves') else halves(body, n)
            if cat not in ('thighs', 'calves'):
                # a belt row (only colour and outline): one pixel out of (or into) its first and last runs, the buckle untouched
                for y, r in enumerate(body):
                    s0 = ''.join(r); t = s0.strip('.')
                    if not t or any(ch in 'mL' for ch in t) or all(ch == '#' for ch in t): continue
                    a0 = s0.index(t[0]); a1 = a0 + len(t)
                    if n > 0: nt = t[0] + t[2:-2] + t[-1]
                    else: nt = t[0] + t[1] + t[1:-1] + t[-2] + t[-1]
                    x = a0 + (len(t) - len(nt)) // 2
                    row = ['.'] * len(r)
                    for k, ch in enumerate(nt): row[x + k] = ch
                    nb[y] = row
            h2 = [f'# {cat}_{kind} {i} from {cat} {i} (seams at {seam})'] + head[1:]
            for y, row in FIXES.get((f'{cat}_{kind}', i), {}).items(): assert len(row) == len(nb[y]); nb[y] = list(row)
            save(f'{cat}_{kind}', i, h2, nb)
            shutil.copy(f'art/src/.{cat}_{i}.npy', f'art/src/.{cat}_{kind}_{i}.npy'); shutil.copy(f'art/src/.{cat}_{i}.e', f'art/src/.{cat}_{kind}_{i}.e')
            print(it, kind, 'seams', seam)
