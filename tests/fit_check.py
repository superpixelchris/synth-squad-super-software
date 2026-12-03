"""Fit checks over random characters and every garment on every body. Fails (exit 1) on any real fit fault.
Usage: python3 tests/fit_check.py <dir written by fit_gen.js and fit_bodies.js>"""
import json, sys, collections, numpy as np
from PIL import Image
OUT = sys.argv[1] if len(sys.argv) > 1 else '/tmp/fit_out'
D = json.load(open(f'{OUT}/meta.json')); M = D['meta']; G = {g: i + 1 for i, g in enumerate(D['groups'])}
fails = collections.defaultdict(list)
def enclosed_h(mask, x, y, reach=2):                   # mask pixels on both sides of (x, y) in its row within reach
    W = mask.shape[1]
    return any(mask[y, x - d] for d in range(1, reach + 1) if x - d >= 0) and any(mask[y, x + d] for d in range(1, reach + 1) if x + d < W)
for m in M:
    k = m['k']; lab = np.array(Image.open(f'{OUT}/l{k:03d}.png'))[..., 0]; comp = np.array(Image.open(f'{OUT}/c{k:03d}.png')); A = comp[..., 3] > 0; H, W = A.shape
    L = lambda *g: np.isin(lab, [G[x] for x in g])
    sl = L('usleeve', 'lsleeve')
    # pieces placed by rules move when another piece is hidden, so 'arm' pixels must also be skin-coloured to count
    skin = {tuple(c) for c in comp[L('head')][:, :3].tolist()}
    armpx = [(y, x) for y, x in np.argwhere(L('uarm', 'larm')) if tuple(comp[y, x, :3].tolist()) in skin]
    # likewise a 'sleeve' pixel that shows skin is arm that a rule moved when the sleeve was hidden, not cloth
    sl = sl & ~np.array([[tuple(c) in skin for c in row] for row in comp[..., :3].tolist()])
    # 1) skin showing through a sleeve: an arm pixel with sleeve on both sides of it and above or below it
    for y, x in armpx:
        horiz = enclosed_h(sl, x, y) and 0 < y < H - 1 and (sl[y - 1, x] or sl[y + 1, x])
        vert = 1 < y < H - 2 and (sl[y - 1, x] or sl[y - 2, x]) and (sl[y + 1, x] or sl[y + 2, x])   # between two sleeve pieces (the elbow)
        if horiz or vert: fails['skin through a sleeve'].append(k); break
    # 2) a background notch at the knee: background between leg pixels on both sides, thigh above
    legs = L('thighs', 'calves'); th = L('thighs'); cr = np.nonzero(L('calves').any(1))[0]
    for y, x in np.argwhere(~A & np.roll(th, 1, 0)):
        if not len(cr) or not (cr.min() - 5 <= y <= cr.min() + 3): continue          # around the knee only
        row = np.nonzero(legs[y])[0]
        outer = len(row) and (x < row.min() + 3 or x > row.max() - 3)        # the outside of the leg, not the gap between the legs
        vert = y + 2 < H and (legs[y + 1, x] or legs[y + 2, x])          # leg above and below: a notch in the outline
        if outer and (enclosed_h(legs, x, y, 1) or vert): fails['notch at the knee'].append(k); break
    # 3) collarbone with nothing beyond it in its row (tank tops excepted)
    if m['top'] and not m['tank']:
        c = L('collar'); nk = np.argwhere(L('neck')); mid = nk[:, 1].mean() if len(nk) else W / 2
        for y, x in np.argwhere(c):
            step = -1 if x < mid else 1; x2 = x + step
            while 0 <= x2 < W and c[y, x2]: x2 += step
            if 0 <= x2 < W and not A[y, x2]: fails['collarbone poking out'].append(k); break
    # 4) a gap at the waist / ankle in the middle of the body (not at the sides, where the arms leave gaps)
    for up, dn, name in ((('top', 'jacket'), ('hips', 'thighs', 'skirt'), 'gap at the waist'), (('calves',), ('shoe',), 'gap at the ankle')):
        u, d = L(*up), L(*dn); cols = np.nonzero(u.any(0) & d.any(0))[0]
        if not len(cols): continue
        for x in cols[len(cols) // 4: len(cols) - len(cols) // 4]:
            a = np.nonzero(u[:, x])[0]; b = np.nonzero(d[:, x])[0]
            if b.min() > a.max() + 1:
                # a gap runs across the leg: the hem ends at about the same row on both sides of this column. A column at a leg's edge
                # (a bloused hem beside a boot shaft over the toe, the space between the heels) is not one
                if not all(0 < xn < W and u[max(0, a.max() - 1): a.max() + 2, xn].any() for xn in (x - 1, x + 1)): continue
                near = np.nonzero(d[:, max(0, x - 4): x + 5].any(1))[0]
                if b.min() > near.min() + 4: continue   # only the toe below this column (beside a boot shaft): not an ankle
                gap = [y for y in range(a.max() + 1, b.min()) if not A[y, x]]
                low = L('thighs', 'calves', 'hips', 'skirt', 'shoe') | (lab == 255)   # 255: pieces split at draw time (shoe toes)
                band = lambda y: sum(1 for xx in range(max(0, x - 2), min(W, x + 3)) if not A[y, xx]) >= 3   # a band, not a pinhole in the art
                reach = (7 if m['body'] == 'big' else 5) if name == 'gap at the ankle' else 3   # (big bodies stand with the legs a pixel further apart each: the space between the calves is 2px wider; and the legs taper a pixel each toward the ankle)
                if any(not enclosed_h(low, x, y, reach) and band(y) for y in gap): fails[name].append(k); break   # not just the space between the legs
    # 5) thin hem narrower than the waistband (no jacket, no skirt)
    if m['body'] == 'thin' and not m['jacket'] and not m['skirt']:
        t = np.argwhere(L('top')); h = np.argwhere(L('hips'))
        if len(t) and len(h):
            t = t[t[:, 0] < h[:, 0].min()]                       # the top's rows above the waistband (the band may be drawn over its hem)
            if not len(t): continue
            tb = t[t[:, 0] == t[:, 0].max()]; hr = h[h[:, 0] == h[:, 0].min()]
            widest = max(np.ptp(t[t[:, 0] == y][:, 1]) for y in set(t[:, 0].tolist()))
            if np.ptp(tb[:, 1]) < 0.6 * widest: continue          # the hem is mostly hidden (a scarf, a prop): nothing to measure
            if hr[:, 1].min() < tb[:, 1].min() - 2 or hr[:, 1].max() > tb[:, 1].max() + 2: fails['thin hem narrower than the hips'].append(k)
# 6) every garment keeps its middle across body types (the columns around the centre-front, pixel for pixel)
try:
    R = json.load(open(f'{OUT}/bv.json'))
    # a body version moved on purpose (a fix in bodies/body_fixes.json) is compared at its moved spot
    BODY = {'thin': 'thin', 'big': 'big', 'pregnant': 'preg'}; SHIFT = {}; HAND = set()
    try:
        EJ = json.load(open('edits.json'))
        for key, d in json.load(open('bodies/body_fixes.json')).items():
            c, i = key.split(':'); base, bod = c.rsplit('_', 1); n = (EJ.get(c, {}).get(i) or {}).get('n')
            if n: SHIFT[(f'{base}:{n}', bod)] = (int(d[0]), int(d[1])); HAND.add((f'{base}:{n}', bod))
        import os
        PFX = json.load(open('piece_fixes.json')) if os.path.exists('piece_fixes.json') else {}   # a fix to the regular piece moves the yardstick: compare relative to it
        for key, d in PFX.items():
            c, i = key.split(':'); n = (EJ.get(c, {}).get(i) or {}).get('n')
            if not n or c not in ('top', 'jacket'): continue
            for bod in ('thin', 'big', 'preg'):
                o = SHIFT.get((f'{c}:{n}', bod), (0, 0)); SHIFT[(f'{c}:{n}', bod)] = (o[0] - int(d[0]), o[1] - int(d[1]))
    except Exception: pass
    for i, r in enumerate(R):
        ims = [np.array(Image.open(f'{OUT}/bv_{i}_{j}.png')) for j in range(4)]
        # the neck column (skin under the face) anchors the middle; compare 7 columns around it in rows the garment has in all four
        reg = ims[0]
        def same(j, cx, dy=0, dx=0):
            band = slice(cx - 1, cx + 2); bj = slice(cx - 1 + dx, cx + 2 + dx); rows = [y for y in range(40, 80) if reg[y, band, 3].any() and ims[j][y + dy, bj, 3].any()]   # rows both have; see-through counts too
            if len(rows) < 6: return False
            return sum(int((np.where(ims[j][y + dy, bj, 3:4] > 0, ims[j][y + dy, bj], 0) != np.where(reg[y, band, 3:4] > 0, reg[y, band], 0)).any()) for y in rows) <= 2
        for j, nm in ((1, 'thin'), (2, 'big'), (3, 'pregnant')):
            fdx, dy = SHIFT.get((r['n'], BODY[nm]), (0, 0))
            if dy: continue                                           # moved up or down by hand: the body under it didn't move, so a pixel match can't apply
            o = np.nonzero(reg[50, :, 3])[0]; mid = int((o.min() + o.max()) / 2) if len(o) else 50   # the middle of the body at chest height
            if (r['n'], BODY[nm]) in HAND: continue                  # placed by hand in the tool: trust it
            elif not any(same(j, cx, 0, fdx) or same(j, cx) for cx in range(mid - 6, mid + 7)): fails['middle changes between body types'].append(f"{r['n']} ({nm})")
except FileNotFoundError: pass
N = len(M)
for name, v in fails.items():
    v2 = sorted(set(v), key=str); print(f'FAIL {name}: {len(v2)}' + (f' of {N}' if isinstance(v2[0], int) else ''), v2[:12])
print('fit checks:', 'all passed' if not fails else f'{len(fails)} kinds of fault'); sys.exit(1 if fails else 0)
