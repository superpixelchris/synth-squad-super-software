"""Lower-body pieces cut from other characters' art sit where they sat on that character (Darrick's heels lift his
trousers: the waist sits low and the hem stops short). Register every imported trouser set to the built-in ones:
the waistband's top row moves up to the usual waistline, and calves that stop short of the usual hem are lengthened by
repeating their plainest rows."""
import json, numpy as np
from PIL import Image
L = json.load(open('layout2.json')); GM, M = L['groupmin'], L['margin']; E = json.load(open('edits.json'))
SH = np.array(Image.open('out/legs.png').convert('RGBA'))
def sheet_rows(cat):                                  # (top row, bottom row) in piece space for each built-in variant
    sec = next(s for s in L['layout']['legs']['sections'] if s.get('cat') == cat); out = {}
    for i, nm in enumerate(sec['names']):
        if not nm or str(i) in E.get(cat, {}): continue
        x0, y0 = sec['x'] + (i % sec['cols']) * sec['cw'], sec['y'] + (i // sec['cols']) * sec['ch']
        ys = np.nonzero(SH[y0:y0 + sec['ch'], x0:x0 + sec['cw'], 3].any(1))[0]
        if len(ys): out[i] = (int(ys.min()) + GM[cat][1] - M, int(ys.max()) + GM[cat][1] - M)
    return out
SHORT = set(json.load(open('native_short.json'))) if __import__('os').path.exists('native_short.json') else set()   # drawn on the short body: placed by the short rig
hips = sheet_rows('hips'); calves = sheet_rows('calves')
waist = int(np.median([t for t, b in hips.values()])); hem = int(np.median([b for t, b in calves.values()]))
moved = []
for k, v in E.get('hips', {}).items():
    if 'file' not in v or v.get('deleted') or f"hips:{v.get('n')}" in SHORT: continue
    a = np.array(Image.open(v['file']).convert('RGBA')); t0 = int(np.nonzero(a[..., 3].any(1))[0].min()); top = v['e'][1] + t0
    if top > waist + 1:                                 # taller at the top (a plain row under the waistband repeated), the bottom stays on the thighs
        n = top - waist; r = min(t0 + 2, a.shape[0] - 1)
        a = np.concatenate([a[:r], np.repeat(a[r:r + 1], n, 0), a[r:]], 0); v['e'][1] -= n
        f = v['file'].replace('.png', '_reg.png'); Image.fromarray(a).save(f); v['file'] = f; moved.append(f"{v.get('n')} waist up {n}")
for k, v in E.get('calves', {}).items():
    if 'file' not in v or v.get('deleted') or f"calves:{v.get('n')}" in SHORT: continue
    a = np.array(Image.open(v['file']).convert('RGBA')); ys = np.nonzero(a[..., 3].any(1))[0]; bot = v['e'][1] + int(ys.max())
    n = hem - bot
    if n <= 1: continue
    A = a.astype(int); H = a.shape[0]
    same = [int(((A[y] != A[y - 1]).any(-1) & (A[y, :, 3] > 0)).sum()) for y in range(1, H)]   # rows like the one above (plain shin)
    rng = range(int(H * 0.25), int(H * 0.75)); y = min(rng, key=lambda r: (same[r - 1], abs(r - H // 2)))
    a = np.concatenate([a[:y], np.repeat(a[y:y + 1], n, 0), a[y:]], 0)
    f = v['file'].replace('.png', '_reg.png'); Image.fromarray(a).save(f); v['file'] = f; moved.append(f"{v.get('n')} hem down {n}")
json.dump(E, open('edits.json', 'w'), indent=1); print('trousers registered:', ', '.join(moved) or 'none', f'(waist {waist}, hem {hem})')
