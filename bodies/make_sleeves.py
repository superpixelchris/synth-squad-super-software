"""Big-body sleeves: Thick arms are 2px wider on the outside, so each sleeve is widened 2px outwards (the inner edge,
against the body, stays put). Split on the plainest column so cuffs, ribs and stripes keep their look."""
import json, numpy as np
from PIL import Image
L = json.load(open('layout2.json')); GM, M = L['groupmin'], L['margin']
sh = np.array(Image.open('out/torso.png').convert('RGBA')); res = {}; GROW = 2
for cat in ('usleeve', 'lsleeve'):
    sec = next(s for s in L['layout']['torso']['sections'] if s.get('cat') == cat)
    for i, nm in enumerate(sec['names']):
        if not nm: continue
        x0, y0 = sec['x'] + (i % sec['cols']) * sec['cw'], sec['y'] + (i // sec['cols']) * sec['ch']
        cell = sh[y0:y0 + sec['ch'], x0:x0 + sec['cw']]; ys, xs = np.nonzero(cell[..., 3])
        u = [int(xs.min()), int(ys.min())]; spr = cell[ys.min():ys.max() + 1, xs.min():xs.max() + 1]; A = spr.astype(int)
        e = [u[0] + GM[cat][0] - M, u[1] + GM[cat][1] - M]
        W = spr.shape[1]; c0 = W // 2
        def score(c):
            if c <= 0 or c >= W - 1: return 1e9
            vis = A[:, c, 3] > 0
            return int((((A[:, c] != A[:, c - 1]).any(1) | (A[:, c] != A[:, c + 1]).any(1)) & vis).sum()) * 4 + abs(c - c0)
        cx = min(range(1, W - 1), key=score)
        out = np.zeros((spr.shape[0], W + GROW, 4), np.uint8)
        out[:, :cx] = spr[:, :cx]                                   # outer half (left in the sheet) keeps its spot...
        for k in range(GROW + 1): out[:, cx + k] = spr[:, cx]       # ...the plain column is repeated...
        out[:, cx + GROW + 1:] = spr[:, cx + 1:]                    # ...and the inner half moves right
        # the sheet's sprite is the left arm's copy, whose inner edge is on the right: keep that edge where it was
        f = f'bodies/{cat}_big_{i}.png'; Image.fromarray(out).save(f)
        res[f'{cat}_big:{i}'] = {'cat': f'{cat}_big', 'i': i, 'file': f, 'e': [e[0], e[1]], 'n': nm}
json.dump(res, open('bodies/sleeves.json', 'w'), indent=1); print(len(res), 'sleeves')
