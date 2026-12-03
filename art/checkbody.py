"""Flag body-version rows whose drawn structure differs from the regular piece (a line lost, doubled or broken)."""
import sys, os, itertools
sys.path.insert(0, 'art')
from bodylegs import load
def tokens(r):
    s = ''.join(r).strip('.')
    out = []
    for ch, g in itertools.groupby(s):
        n = len(list(g))
        out.append(ch if ch in 'mL.' or True else ch)
        if ch not in 'mL#' + '.' and n > 0: pass
    # runs: keep the char, and the length only for thin lines (1-2 px of '#' or colour)
    res = []
    for ch, g in itertools.groupby(s):
        n = len(list(g)); res.append((ch, (1 if n == 1 else 'n') if ch not in 'mL' else None))
    return res
bad = 0
for cat, kinds, N in (('hips', ('thin', 'big'), 18), ('thighs', ('big',), 18), ('calves', ('big',), 18), ('skirt', ('thin', 'big'), 4)):
    for i in range(N):
        if not os.path.exists(f'art/src/{cat}_{i}.txt'): continue
        _, reg = load(cat, i)
        for k in kinds:
            p = f'art/src/{cat}_{k}_{i}.txt'
            if not os.path.exists(p): continue
            _, b = load(f'{cat}_{k}', i)
            norm = lambda t: [(c, None) for c, n in t[:1]] + t[1:-1] + [(c, None) for c, n in t[-1:]] if t else t
            rows = [y for y in range(len(reg)) if norm(tokens(reg[y])) != norm(tokens(b[y]))]
            if rows: bad += 1; print(f'{cat}_{k} {i}: rows {rows}')
print('flagged', bad)
