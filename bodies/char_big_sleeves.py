"""Big-body versions of every sleeve that lacks one (the character sleeves added after bodies/make_sleeves.py):
Thick arms are 2px wider, so each sleeve is widened 2px at its plainest column, same as make_sleeves.py."""
import json, numpy as np
from PIL import Image
E = json.load(open('edits.json')); GROW = 2; BASE_BIG = {'usleeve': 4, 'lsleeve': 7}   # big versions already in the sheet: 0..n-1
def widen(spr):
    A = spr.astype(int); W = spr.shape[1]; c0 = W // 2
    def score(c):
        if c <= 0 or c >= W - 1: return 1e9
        vis = A[:, c, 3] > 0
        return int((((A[:, c] != A[:, c - 1]).any(1) | (A[:, c] != A[:, c + 1]).any(1)) & vis).sum()) * 4 + abs(c - c0)
    cx = min(range(1, W - 1), key=score); out = np.zeros((spr.shape[0], W + GROW, 4), np.uint8)
    out[:, :cx] = spr[:, :cx]
    for k in range(GROW + 1): out[:, cx + k] = spr[:, cx]
    out[:, cx + GROW + 1:] = spr[:, cx + 1:]; return out
n = 0
for cat, first in BASE_BIG.items():
    big = E.setdefault(cat + '_big', {})
    for k, v in E.get(cat, {}).items():
        if int(k) < first or k in big or v.get('deleted') or 'file' not in v: continue
        spr = np.array(Image.open(v['file']).convert('RGBA')); f = f'bodies/charbig/{cat}_big_{k}.png'
        Image.fromarray(widen(spr)).save(f); big[k] = {'file': f, 'e': list(v['e']), 'n': v.get('n', '')}; n += 1
json.dump(E, open('edits.json', 'w'), indent=1); print(n, 'big sleeves added')
