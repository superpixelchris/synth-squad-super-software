#!/usr/bin/env python3
"""Colour distance of the far-side pixels from the original drawings: python3 fardist.py FAR0_DIR BEFORE_DIR NOW_DIR
Far-side pixels = pixels of the new body at 3/4 that the far-side step changes (the 5g render against the same build with the step off, FAR0_DIR),
that the original also draws. Distances in OKLab x100: 'hue' = distance in the colour plane only (a, b), 'full' = with lightness.
'hue moved by the step' = colour-plane distance between the pixel with the step and the same pixel without it.
'weak' = the far pixels whose colour before the step is weak (chroma < 0.03): the ones this fix is about."""
import sys, os, numpy as np
from PIL import Image
REPO = os.path.abspath(os.path.join(os.path.dirname(os.path.abspath(__file__)), '..', '..', '..')); ORIG = os.path.join(REPO, 'cast_originals_2026-11-30', 'pictures')
def lab(rgb):
    c = rgb.astype(float) / 255; c = np.where(c <= 0.04045, c / 12.92, ((c + 0.055) / 1.055) ** 2.4)
    l = 0.4122214708 * c[..., 0] + 0.5363325363 * c[..., 1] + 0.0514459929 * c[..., 2]; m = 0.2119034982 * c[..., 0] + 0.6806995451 * c[..., 1] + 0.1073969566 * c[..., 2]
    s = 0.0883024619 * c[..., 0] + 0.2817188376 * c[..., 1] + 0.6299787005 * c[..., 2]; l, m, s = np.cbrt(l), np.cbrt(m), np.cbrt(s)
    return np.stack([0.2104542553 * l + 0.7936177850 * m - 0.0040720468 * s, 1.9779984951 * l - 2.4285922050 * m + 0.4505937099 * s, 0.0259040371 * l + 0.7827717662 * m - 0.8086757660 * s], -1)
def load(p): return np.asarray(Image.open(p).convert('RGBA'))
f0, bd, nd = sys.argv[1:4]
print('| character | view | far px | weak-colour px | hue dist before | now | weak: hue dist before | now | weak: full dist before | now | weak: hue moved by the step, before | now |\n|---|---|---|---|---|---|---|---|---|---|---|---|')
for n in ['Frank', 'Roddy', 'Lauren', 'Darrick', 'Sophia', 'Charles', 'Timi']:
    og = load(os.path.join(ORIG, n + '_4views_1x.png'))
    for i, k in ((0, 'q'), (2, 'qb')):
        o = og[:, i * 80:i * 80 + 80]; z = load(os.path.join(f0, 'far0_%s_%s.png' % (n, k))); b = load(os.path.join(bd, 'cast', 'cast_%s_n_%s.png' % (n, k))); w = load(os.path.join(nd, 'cast', 'cast_%s_n_%s.png' % (n, k)))
        m = (z != b).any(2) & (o[..., 3] > 127) & (b[..., 3] > 127); lo, lz, lb, lw = lab(o[..., :3]), lab(z[..., :3]), lab(b[..., :3]), lab(w[..., :3])
        weak = m & (np.hypot(lz[..., 1], lz[..., 2]) < 0.03)
        def d(x, mm, full=False):
            e = x - lo; return 100 * float(np.sqrt((e ** 2).sum(-1) if full else (e[..., 1:] ** 2).sum(-1))[mm].mean()) if mm.any() else 0
        def mv(x, mm): return 100 * float(np.sqrt(((x - lz)[..., 1:] ** 2).sum(-1))[mm].mean()) if mm.any() else 0
        r = [int(m.sum()), int(weak.sum()), d(lb, m), d(lw, m), d(lb, weak), d(lw, weak), d(lb, weak, 1), d(lw, weak, 1), mv(lb, weak), mv(lw, weak)]
        print('| %s | %s | %d | %d | %.2f | %.2f | %.2f | %.2f | %.2f | %.2f | %.2f | %.2f |' % (n, '3/4 front' if k == 'q' else '3/4 behind', *r))
