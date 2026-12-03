"""Suit tee and Undershirt were cut from art where trousers and a jacket hid parts of them: the hem splits around the
trousers and the right shoulder has a notch. Finish them: a straight hem where the split starts, and the right edge's
notches filled (base colour inside, the edge colour moved out)."""
import json, numpy as np
from PIL import Image
E = json.load(open('edits.json')); NAMES = {'Suit tee', 'Undershirt'}
def edges(a, y):
    o = np.nonzero(a[y, :, 3])[0]; return (o.min(), o.max()) if len(o) else (None, None)
def finish(a):
    H, W = a.shape[:2]
    # 1) the hem: first row (below 60%) with a see-through gap between its edges ends the shirt; the row above becomes the hem
    cut = H
    for y in range(int(H * 0.6), H):
        l, r = edges(a, y)
        if l is None or (a[y, l:r + 1, 3] == 0).any(): cut = y; break
    a = a[:cut].copy(); y = cut - 1; l, r = edges(a, y); edge = a[y, l].copy()
    a[y, l:r + 1] = edge                                     # a straight hem in the edge colour
    for yy in (y - 1, y - 2):                                # leftover waist lines just above it (the trousers' old edge) become shirt
        row = a[yy]; base = row[l + 1].copy(); x = l + 1
        while x < r:
            if (row[x, :3] == edge[:3]).all() and row[x, 3]:
                x2 = x
                while x2 < r and (row[x2, :3] == edge[:3]).all(): x2 += 1
                if x2 - x >= 3 and (row[x - 1, :3] != edge[:3]).any() and (row[x2, :3] != edge[:3]).any(): row[x:x2] = row[x - 1]
                x = x2
            else: x += 1
    # 2) the right edge: fill notches (closing over +-6 rows) in the top 40%
    H = a.shape[0]; R = [edges(a, y)[1] for y in range(H)]
    for y in range(1, int(H * 0.4)):
        lo = [R[j] for j in range(max(0, y - 6), y) if R[j] is not None]; hi = [R[j] for j in range(y + 1, min(H, y + 7)) if R[j] is not None]
        if not lo or not hi: continue
        want = min(max(lo), max(hi))
        if R[y] is not None and want > R[y]:
            base = a[y, R[y] - 1].copy(); ed = a[y, R[y]].copy()
            if a.shape[1] <= want: a = np.concatenate([a, np.zeros((H, want + 1 - a.shape[1], 4), np.uint8)], 1)
            a[y, R[y]:want] = base; a[y, want] = ed
    for y in range(H): R[y] = edges(a, y)[1]
    return a
tee = next(v for v in E['top'].values() if v.get('n') == 'Tee' and 'file' in v)
TEE_BOTTOM = tee['e'][1] + Image.open(tee['file']).height          # hems end where the Tee's does, over the waistband
n = 0
for k, v in E.get('top', {}).items():
    if v.get('n') in NAMES and 'file' in v and not v.get('deleted'):
        a = finish(np.array(Image.open(v['file']).convert('RGBA')))
        more = TEE_BOTTOM - (v['e'][1] + a.shape[0])
        if more > 0: a = np.concatenate([a[:-1], np.repeat(a[-2:-1], more, 0), a[-1:]], 0)   # longer: repeat the row above the hem
        f = v['file'].replace('.png', '_fin.png')
        Image.fromarray(a).save(f); v['file'] = f; n += 1
json.dump(E, open('edits.json', 'w'), indent=1); print(n, 'tees finished')
