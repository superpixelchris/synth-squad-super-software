import json, sys, os
from PIL import Image
import numpy as np
D = sys.argv[1]
o = json.load(open(D + '/out.json'))
out = o['out']; print('errs', o.get('errs'))
print({k: v for k, v in out.items() if k.endswith('_slot')})
def load(n): return np.array(Image.open(D + '/' + n + '.png').convert('RGBA')).astype(int)
def diffbox(a, b):
    d = np.any(a != b, axis=2); ys, xs = np.nonzero(d)
    if len(ys) == 0: return None
    return d, (xs.min(), xs.max(), ys.min(), ys.max(), int(d.sum()))
def rows(d, y0, y1):
    r = []
    for y in range(y0, y1 + 1):
        xs = np.nonzero(d[y])[0]
        r.append('%d:%s' % (y, '%d-%d(%d)' % (xs.min(), xs.max(), len(xs)) if len(xs) else '-'))
    return ' '.join(r)
import re
tags = sorted(set(re.sub(r'_(q|f|qb|b)$', '', k) for k in out if not k.endswith('_slot') and k != 'list'))
for t in tags:
    base = re.sub(r'_(own|Muffler.*|Scarf.*|3Dglasses.*)$', '_none', t) if not t.startswith('Plain') else t[:6] + '_none'
    for v in ['q', 'f', 'qb', 'b']:
        its = out.get(t + '_' + v) or []
        nw = [i for i in its if i[0] == 'neckwear']; nk = [i for i in its if i[0] == 'neck']
        line = '%-28s %-2s nw=%s neck=%s' % (t, v, [i[2:7] for i in nw], [i[2:6] for i in nk])
        if base != t and os.path.exists(D + '/' + base + '_' + v + '.png'):
            r = diffbox(load(t + '_' + v), load(base + '_' + v))
            if r:
                d, bb = r; line += ' | diff cols %d-%d rows %d-%d n=%d' % bb
                if '-r' in sys.argv: line += '\n      ' + rows(d, bb[2], min(bb[3], bb[2] + 9))
            else: line += ' | no diff'
        print(line)
