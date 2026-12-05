import json, sys, os, re
from PIL import Image
import numpy as np
D = sys.argv[1]; views = sys.argv[2].split(',')
o = json.load(open(D + '/out.json'))['out']
def load(n): return np.array(Image.open(D + '/' + n + '.png').convert('RGBA')).astype(int)
tags = sorted(set(re.sub(r'_(f|qb|b)(_skin)?$', '', k) for k in o if re.search(r'_(f|qb|b)$', k)))
print('%-26s %-2s | band rows, cols (centre) | neck cols (centre) | skin beside the band, per row: left/right' % ('look', 'v'))
for t in tags:
    if t.endswith('_none'): continue
    base = re.sub(r'_(Muffler|Scarf).*$', '_none', t)
    for v in views:
        a, b = load(t + '_' + v), load(base + '_' + v)
        skin = set(tuple(map(int, s.split(','))) for s in o[base + '_' + v + '_skin'])
        d = np.any(a != b, axis=2); d[:28] = False; d[52:] = False
        nw = [i for i in o[t + '_' + v] if i[0] == 'neckwear']; nk = [i for i in o[t + '_' + v] if i[0] == 'neck']
        if not nw: print('%-26s %-2s | no neckwear piece' % (t, v)); continue
        y0, h = nw[0][2], nw[0][4]
        res = []; Ls = []; Rs = []
        for y in range(y0, y0 + h):
            xs = np.nonzero(d[y])[0]
            if not len(xs): res.append('-'); continue
            # the band: the longest run of changed pixels on this row
            runs = np.split(xs, np.nonzero(np.diff(xs) > 1)[0] + 1); run = max(runs, key=len); L, R = int(run[0]), int(run[-1]); Ls.append(L); Rs.append(R)
            l = 0; x = L - 1
            while x >= 0 and tuple(a[y, x, :3]) in skin and a[y, x, 3] > 200: l += 1; x -= 1
            r = 0; x = R + 1
            while x < 80 and tuple(a[y, x, :3]) in skin and a[y, x, 3] > 200: r += 1; x += 1
            res.append('%d/%d' % (l, r))
        if not Ls: print('%-26s %-2s | band not on the figure (piece at cols %d-%d)' % (t, v, nw[0][1], nw[0][1] + nw[0][3] - 1)); continue
        L, R = min(Ls), max(Rs)
        if v == 'qb': nc = [79 - (nk[0][1] + nk[0][3] - 1), 79 - nk[0][1]]
        else: nc = [nk[0][1], nk[0][1] + nk[0][3] - 1]
        print('%-26s %-2s | rows %d-%d cols %d-%d (%.1f) | %d-%d (%.1f) | %s' % (t, v, y0, y0 + h - 1, L, R, (L + R) / 2, nc[0], nc[1], (nc[0] + nc[1]) / 2, ' '.join(res)))
