import sys
from PIL import Image
import numpy as np
R, O = sys.argv[1], sys.argv[2]
for n in ['Charles', 'Roddy']:
    o = np.array(Image.open(O + '/%s_4views_1x.png' % n).convert('RGBA')).astype(int)
    for body in [0, 1]:
        for vi, v in enumerate(['q', 'f', 'qb', 'b']):
            a = np.array(Image.open(R + '/%s%d_own_%s.png' % (n, body, v)).convert('RGBA')).astype(int)
            b = o[:, vi * 80:vi * 80 + 80]
            d = np.any(a != b, axis=2)
            ys, xs = np.nonzero(d)
            hd = d[:46].sum()
            print(n, 'new body' if body else "today's body", v, 'differ from original:', int(d.sum()), 'px; above row 46 (head, neck, collar):', int(hd), ('rows %d-%d cols %d-%d' % (ys[ys < 46].min(), ys[ys < 46].max(), xs[ys < 46].min(), xs[ys < 46].max())) if hd else '')
