"""Thin, big and pregnant versions of the character tops and jackets (added after bodies/make_bodies.py ran), made the
same way: rows split down the body's middle and pushed apart / together. Reuses make_bodies.py's reshape."""
import json, numpy as np
from PIL import Image
src = open('bodies/make_bodies.py').read(); exec(src[:src.index('res = {}')])   # PROFILE, reshape (no sheet loop)
E = json.load(open('edits.json')); n = 0
for cat in ('top', 'jacket'):
    for k, v in E.get(cat, {}).items():
        if v.get('deleted') or 'file' not in v: continue
        todo = [kind for kind in ('thin', 'big', 'preg') if k not in E.get(f'{cat}_{kind}', {})]
        if not todo: continue
        spr = np.array(Image.open(v['file']).convert('RGBA')); A = spr.astype(int); H, W = spr.shape[:2]
        if W < 20 or H < 25: continue                     # a shirt front that shows inside a suit's opening: same on every body
        r = spr[int(H * 0.4)]; o = np.nonzero(r[:, 3])[0]; c0 = int(round((o.min() + o.max() + 1) / 2))
        def score(c):
            if c <= 0 or c >= W - 1: return 1e9
            col, l, rr = A[:, c], A[:, c - 1], A[:, c + 1]; vis = col[:, 3] > 0
            return int(((col != l).any(1) & vis).sum() + ((col != rr).any(1) & vis).sum()) * 4 + abs(c - c0)
        def detail(c):
            if c < 1 or c >= W - 1: return 1e9
            vis = np.nonzero(A[:, c, 3] > 0)[0]
            if len(vis) < 3: return 0
            inner = A[vis[1]:vis[-1], c]; ink = int(((inner[:, 3] > 0) & (inner[:, 0] < 100)).sum())
            return ink * 10 + int((((A[:, c] != A[:, c - 1]).any(1) | (A[:, c] != A[:, c + 1]).any(1)) & (A[:, c, 3] > 0)).sum())
        cx = min(range(c0 - 5, c0 + 6), key=score)
        cxt = min(range(c0 - 6, c0 + 7), key=lambda c: sum(detail(q) for q in range(c - 2, c + 2)) * 4 + abs(c - c0))
        for kind in todo:
            new, dx = reshape(spr, kind, cxt if kind == 'thin' else cx)
            f = f'bodies/charbig/{cat}_{kind}_{k}.png'; Image.fromarray(new).save(f)
            E.setdefault(f'{cat}_{kind}', {})[k] = {'file': f, 'e': [v['e'][0] + dx, v['e'][1]], 'n': v.get('n', '')}; n += 1
json.dump(E, open('edits.json', 'w'), indent=1); print(n, 'body versions added')
