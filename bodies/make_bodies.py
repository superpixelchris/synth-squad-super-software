"""Thin, big and pregnant versions of every top and jacket: each row is split down the body's middle and the two
halves pushed apart (big / pregnant) or together (thin), the middle column filling any gap, so outlines, shading and
details keep the original drawing. Writes sprites to bodies/<cat>_<i>.png and their positions to bodies/bodies.json."""
import json, math, numpy as np
from PIL import Image
L = json.load(open('layout2.json')); GM, M = L['groupmin'], L['margin']
sh = np.array(Image.open('out/torso.png').convert('RGBA'))
smooth = lambda a, b, t: 0.0 if t <= a else 1.0 if t >= b else (lambda u: u * u * (3 - 2 * u))((t - a) / (b - a))
bump = lambda a, b, t: 0.0 if t <= a or t >= b else math.sin(math.pi * (t - a) / (b - a))
PROFILE = {   # pixels each side moves out (+) or in (-) at height t (0 = top of the sprite, 1 = bottom)
 'thin': lambda t: -(1 + 1.0 * smooth(0.25, 0.6, t)),
 'big':  lambda t: 1 + 2 * smooth(0.12, 0.55, t) - 1 * smooth(0.88, 1.0, t),
 'preg': lambda t: 1 + 2 * smooth(0.12, 0.55, t) - 1 * smooth(0.88, 1.0, t),
}
# pregnant: the bump shows most on the side the body faces (screen right), a little on the other
PREG_EXTRA = (lambda t: 1 * bump(0.45, 1.02, t), lambda t: 4 * bump(0.42, 1.04, t))
def reshape(a, kind, cx):
    H, W = a.shape[:2]; base = [int(round(PROFILE[kind](y / max(1, H - 1)))) for y in range(H)]
    exL = [int(round(PREG_EXTRA[0](y / max(1, H - 1)))) if kind == 'preg' else 0 for y in range(H)]
    exR = [int(round(PREG_EXTRA[1](y / max(1, H - 1)))) if kind == 'preg' else 0 for y in range(H)]
    if not a[..., 3].any(): return None, 0
    pad = max(0, max(b + max(l, r) for b, l, r in zip(base, exL, exR))); out = np.zeros((H, W + 2 * pad, 4), np.uint8)
    for y in range(H):
        w, row = base[y], a[y]
        if w >= 0:
            wl, wr = w + exL[y], w + exR[y]
            out[y, pad - wl: pad - wl + cx] = row[:cx]                      # left half moves left
            out[y, pad + cx + wr: pad + W + wr] = row[cx:]                  # right half moves right
            for k in range(wl + wr): out[y, pad - wl + cx + k] = row[cx]    # the plain split column fills the gap
        else:
            n = -w; l = row[:max(0, cx - n)]; r = row[cx + n:]
            out[y, pad + n: pad + n + len(l)] = l
            out[y, pad + cx - n: pad + cx - n + len(r)] = r
    ys, xs = np.nonzero(out[..., 3]); x0 = int(xs.min())
    return out[ys.min():ys.max() + 1, x0:xs.max() + 1], x0 - pad      # sprite, how far its left edge moved
res = {}
for cat in ('top', 'jacket'):
    sec = next(s for s in L['layout']['torso']['sections'] if s.get('cat') == cat)
    for i, nm in enumerate(sec['names']):
        if not nm: continue
        x0, y0 = sec['x'] + (i % sec['cols']) * sec['cw'], sec['y'] + (i // sec['cols']) * sec['ch']
        cell = sh[y0:y0 + sec['ch'], x0:x0 + sec['cw']]
        ys, xs = np.nonzero(cell[..., 3]); u = [int(xs.min()), int(ys.min())]
        spr = cell[ys.min():ys.max() + 1, xs.min():xs.max() + 1]
        e = [u[0] + GM[cat][0] - M, u[1] + GM[cat][1] - M]
        # the body's middle: centre of the drawing across the chest
        r = spr[int(spr.shape[0] * 0.4)]; o = np.nonzero(r[:, 3])[0]; c0 = int(round((o.min() + o.max() + 1) / 2))
        # split on the plainest column near the middle, so buttons, plackets, ties and prints aren't stretched
        A = spr.astype(int)
        def score(c):
            if c <= 0 or c >= spr.shape[1] - 1: return 1e9
            col, l, rr = A[:, c], A[:, c - 1], A[:, c + 1]; vis = col[:, 3] > 0
            return int(((col != l).any(1) & vis).sum() + ((col != rr).any(1) & vis).sum()) * 4 + abs(c - c0)
        cx = min(range(c0 - 5, c0 + 6), key=score)
        A = spr.astype(int)
        # thin: the columns taken out must be plain too (keeps prints like FIT whole)
        def detail(c):                                 # dark ink inside the shape (prints, seams, buttons) counts heavily
            if c < 1 or c >= spr.shape[1] - 1: return 1e9
            vis = np.nonzero(A[:, c, 3] > 0)[0]
            if len(vis) < 3: return 0
            inner = A[vis[1]:vis[-1], c]; ink = int(((inner[:, 3] > 0) & (inner[:, 0] < 100)).sum())
            return ink * 10 + int((((A[:, c] != A[:, c - 1]).any(1) | (A[:, c] != A[:, c + 1]).any(1)) & (A[:, c, 3] > 0)).sum())
        cxt = min(range(c0 - 6, c0 + 7), key=lambda c: sum(detail(k) for k in range(c - 2, c + 2)) * 4 + abs(c - c0))
        for kind in ('thin', 'big', 'preg'):
            new, dx = reshape(spr, kind, cxt if kind == 'thin' else cx)
            f = f'bodies/{cat}_{kind}_{i}.png'; Image.fromarray(new).save(f)
            res[f'{cat}_{kind}:{i}'] = {'cat': f'{cat}_{kind}', 'i': i, 'file': f, 'e': [e[0] + dx, e[1]], 'n': nm, 'size': [int(new.shape[1]), int(new.shape[0])], 'from': [int(spr.shape[1]), int(spr.shape[0])]}
json.dump(res, open('bodies/bodies.json', 'w'), indent=1)
print(len(res), 'sprites')
