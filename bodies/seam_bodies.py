"""Thin, big and pregnant versions of every top and jacket, made at the side seams.
Each garment keeps its middle exactly as drawn (placket, buttons, pockets, prints, lapels, the opening of a jacket),
fixed to its centre-front line (the middle of the neck opening). Width is added or taken away only at a plain column
just inside each outline (the side panels), by a different amount per row to shape the shoulders and belly, so the
outline curves while nothing inside drifts, smears or shears. Thin comes back to full width at the hem, so it still covers
the hips. Replaces make_bodies.py / char_bodies.py (split down the middle). Writes edits.json entries <cat>_<kind>."""
import json, math, os, numpy as np
from PIL import Image
L = json.load(open('layout2.json')); GM, M = L['groupmin'], L['margin']; E = json.load(open('edits.json'))
SHEET = np.array(Image.open('out/torso.png').convert('RGBA'))
smooth = lambda a, b, t: 0.0 if t <= a else 1.0 if t >= b else (lambda u: u * u * (3 - 2 * u))((t - a) / (b - a))
bump = lambda a, b, t: 0.0 if t <= a or t >= b else math.sin(math.pi * (t - a) / (b - a))
PROFILE = {   # pixels each side moves out (+) or in (-) at height t (0 = top, 1 = bottom)
    'thin': lambda t: -(1 + 1.0 * smooth(0.2, 0.45, t) - 2.0 * smooth(0.6, 0.82, t)),   # full width again at the hem, over the hips
    'big':  lambda t: 1 + 2 * smooth(0.12, 0.55, t) - 1 * smooth(0.88, 1.0, t),
    'preg': lambda t: 1 + 2 * smooth(0.12, 0.55, t) - 1 * smooth(0.88, 1.0, t)}
PREG_EXTRA = (lambda t: 1 * bump(0.45, 1.02, t), lambda t: 4 * bump(0.42, 1.04, t))   # the bump: mostly on the side the body faces
os.makedirs('bodies/seam', exist_ok=True)

def regular_sprites(cat):
    sec = next(s for s in L['layout']['torso']['sections'] if s.get('cat') == cat); n = max(len(sec['names']), 1 + max([int(k) for k in E.get(cat, {})] or [0]))
    for i in range(n):
        ed = E.get(cat, {}).get(str(i))
        if ed and ed.get('deleted'): continue
        if ed and 'file' in ed: yield i, ed.get('n', ''), np.array(Image.open(ed['file']).convert('RGBA')), list(ed['e']); continue
        if i >= len(sec['names']) or not sec['names'][i]: continue
        x0, y0 = sec['x'] + (i % sec['cols']) * sec['cw'], sec['y'] + (i // sec['cols']) * sec['ch']
        cell = SHEET[y0:y0 + sec['ch'], x0:x0 + sec['cw']]; ys, xs = np.nonzero(cell[..., 3])
        if not len(ys): continue
        yield i, sec['names'][i], cell[ys.min():ys.max() + 1, xs.min():xs.max() + 1], [int(xs.min()) + GM[cat][0] - M, int(ys.min()) + GM[cat][1] - M]

def centre_front(a):
    H, W = a.shape[:2]; best = None
    for y in range(min(6, H)):
        o = np.nonzero(a[y, :, 3])[0]
        if len(o) < 2: continue
        run, start, runs = 0, None, []
        for x in range(o.min(), o.max() + 1):
            if a[y, x, 3] == 0: start = x if start is None else start
            elif start is not None: runs.append((x - start, start, x - 1)); start = None
        if runs:
            g = max(runs)
            if best is None or g[0] > best[0]: best = g
    cf = (best[1] + best[2]) / 2 if best else W / 2
    return min(max(cf, W * 0.3), W * 0.7)

def plain(a, y, x):                                    # same colour as both horizontal neighbours
    W = a.shape[1]
    return 0 < x < W - 1 and a[y, x, 3] and (a[y, x] == a[y, x - 1]).all() and (a[y, x] == a[y, x + 1]).all()

def seam_cols(a, cf):
    """One seam column per side for the whole garment, so every row is stretched in the same column and nothing inside
    shears: the column most rows have as their first plain pixel in from the outline (side-panel fabric, outside the
    pockets and plackets)."""
    H, W = a.shape[:2]; votes = ({}, {})
    for y in range(H):
        o = np.nonzero(a[y, :, 3])[0]
        if not len(o): continue
        l, r = o.min(), o.max()
        for x in range(l + 1, int(cf) - 1):
            if plain(a, y, x): votes[0][x] = votes[0].get(x, 0) + 1; break
        for x in range(r - 1, int(math.ceil(cf)) + 1, -1):
            if plain(a, y, x): votes[1][x] = votes[1].get(x, 0) + 1; break
    sL = max(votes[0], key=lambda x: (votes[0][x], -x)) if votes[0] else None
    sR = max(votes[1], key=lambda x: (votes[1][x], x)) if votes[1] else None
    return sL, sR

def row_seam(a, y, s, side, cf):
    """This row's seam: the garment's seam column; where the row is narrower than that (shoulders, hem), just inside its outline."""
    o = np.nonzero(a[y, :, 3])[0]
    if not len(o) or s is None: return None
    l, r = o.min(), o.max()
    if side < 0:
        if l < s < cf - 1: return s
        return l + 1 if s <= l and l + 1 < cf - 1 else None
    if cf + 1 < s < r: return s
    return r - 1 if s >= r and r - 1 > cf + 1 else None

def reshape(a, kind):
    H, W = a.shape[:2]; cf = centre_front(a); sL, sR = seam_cols(a, cf)
    t = lambda y: y / max(1, H - 1)
    dL = [int(round(PROFILE[kind](t(y)) + (PREG_EXTRA[0](t(y)) if kind == 'preg' else 0))) for y in range(H)]
    dR = [int(round(PROFILE[kind](t(y)) + (PREG_EXTRA[1](t(y)) if kind == 'preg' else 0))) for y in range(H)]
    pad = max(0, max(dL + dR)) + 2; out = np.zeros((H, W + 2 * pad, 4), np.uint8)
    for y in range(H):
        row = a[y]; new = np.zeros((W + 2 * pad, 4), np.uint8); new[pad:pad + W] = row
        sl = row_seam(a, y, sL, -1, cf) if dL[y] else None; sr = row_seam(a, y, sR, 1, cf) if dR[y] else None
        if sl is not None:
            d = dL[y]
            if d > 0: new[pad - d:pad + sl - d] = row[:sl]; new[pad + sl - d:pad + sl] = row[sl]        # outer part out, seam repeated
            else:
                k = min(-d, sl); new[pad + k:pad + sl + 1] = row[:sl - k + 1]; new[pad:pad + k] = 0     # columns at the seam taken out
        if sr is not None:
            d = dR[y]
            if d > 0: new[pad + sr + 1:pad + sr + 1 + d] = row[sr]; new[pad + sr + 1 + d:pad + W + d] = row[sr + 1:]
            else:
                k = min(-d, W - sr); new[pad + sr:pad + W - k] = row[sr + k:]; new[pad + W - k:pad + W] = 0
        out[y] = new
    ys, xs = np.nonzero(out[..., 3]); x0 = int(xs.min())
    return out[ys.min():ys.max() + 1, x0:xs.max() + 1], x0 - pad, int(ys.min())

BF = json.load(open('bodies/body_fixes.json')) if os.path.exists('bodies/body_fixes.json') else {}   # position fixes made in the tool to body versions
n = 0
for cat in ('top', 'jacket'):
    for i, nm, spr, e in regular_sprites(cat):
        H, W = spr.shape[:2]
        for kind in ('thin', 'big', 'preg'):
            key = f'{cat}_{kind}'
            if W < 20 or H < 25:                          # a shirt front shown inside a suit: the same on every body
                E.setdefault(key, {}).pop(str(i), None); continue
            new, dx, dy = reshape(spr, kind); f = f'bodies/seam/{key}_{i}.png'; Image.fromarray(new).save(f)
            fx = BF.get(f'{key}:{i}', [0, 0])
            E.setdefault(key, {})[str(i)] = {'file': f, 'e': [e[0] + dx + fx[0], e[1] + dy + fx[1]], 'n': nm}; n += 1
json.dump(E, open('edits.json', 'w'), indent=1); print(n, 'body versions (side seams)')
