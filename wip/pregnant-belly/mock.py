# Mock-ups of the belly from the front, painted on today's tiles, to choose a look before building it. python3 mock.py out.png
import sys, math
import numpy as np
from PIL import Image
T = 'tiles/base/'
def tones(a, y0, y1):
    from collections import Counter
    c = Counter(tuple(int(v) for v in p) for p in a[y0:y1, 30:50].reshape(-1, 4) if p[3] == 255).most_common(4)
    cols = sorted([k for k, _ in c[:3]], key=lambda k: -(k[0] * 3 + k[1] * 6 + k[2])); return cols
def arc(cx, cy, rx, ry):
    # the lower contour of an ellipse: column -> row
    out = {}
    for x in range(int(cx - rx), int(cx + rx) + 1):
        d = (x + 0.5 - cx) / rx
        if abs(d) < 1: out[x] = int(round(cy + ry * math.sqrt(1 - d * d) - 0.5))
    return out
def paint(a, A, main, shade, line, lo=30, hi=49, above=None, below=1):
    for x, y in A.items():
        if not lo <= x <= hi: continue
        a[y, x] = line
        for k in range(1, below + 1):
            if tuple(a[y + k, x]) == tuple(main): a[y + k, x] = shade
        n = above(x) if above else 0
        for k in range(1, n + 1):
            if tuple(a[y - k, x]) == tuple(main): a[y - k, x] = shade
    return a
out = []
for name in ('bare', 'tee'):
    a0 = np.array(Image.open(T + 't_%s_regular_f_1.png' % name).convert('RGBA'))
    if name == 'bare': main, shade, dark = tones(a0, 76, 116); line = tuple((np.array(dark) + (np.array(shade) - np.array(dark)) * 0.25).astype(int))
    else: main, shade, dark = tones(a0, 44, 76); line = tuple((np.array(dark) + (np.array(shade) - np.array(dark)) * 0.25).astype(int))
    out.append(a0)
    cres = lambda x: 0 if x < 40 else 1 if x < 45 else 2
    V = [(1, 1, None), (1, 1, cres)] if name == 'bare' else [(1, 9, None), (0, 9, None), (1, 9, cres), (0, 9, cres)]
    for (ln, be, ab) in V:
        a = a0.copy()
        if name == 'tee':                                   # the flat band goes: the belly's own shade takes its place
            m = (a[60:75, 30:50] == np.array(shade)).all(2); a[60:75, 30:50][m] = main
        out.append(paint(a, arc(40, 62, 11.5, 11.5), main, shade, line if ln else shade, above=ab, below=be))
    if name == 'bare': out += [a0, a0]
Z = 8; x0, x1, y0, y1 = 18, 62, 40, 92; w, h = (x1 - x0) * Z, (y1 - y0) * Z
S = Image.new('RGBA', (5 * (w + 6), 2 * (h + 6)), (207, 214, 223, 255))
for i, a in enumerate(out): S.alpha_composite(Image.fromarray(a).crop((x0, y0, x1, y1)).resize((w, h), Image.NEAREST), ((i % 5) * (w + 6), (i // 5) * (h + 6)))
S.save(sys.argv[1])
