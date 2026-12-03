"""Add the V4 / Sophia pieces (v4/pieces.json) to the template: edits.json entries at the next free index of each category.
Positions: from reference variants measured in the current tool (v4/meas4.json: where a variant's sprite sits in its cell
(u) and where the tool draws it); tops from Darrick's shirt (its cell position and screen position are both known).
Safe to re-run: pieces already added (same category + name) are replaced in place."""
import json, numpy as np
from PIL import Image
P = json.load(open('v4/pieces.json')); MEAS = json.load(open('v4/meas4.json')); L = json.load(open('layout2.json'))
GM, M = L['groupmin'], L['margin']; E = json.load(open('edits.json'))
names = {s['cat']: s['names'] for sh in L['layout'].values() for s in sh['sections'] if s.get('cat')}
CH = json.load(open('chars/pieces.json'))
BROW_SETS = ['Thick', 'Thin', 'Old', 'Frank', 'Timi', 'Lauren', 'Darrick', 'Sophia']
TX_SHIFT = {'r_usleeve': -3, 'r_lsleeve': -3}       # Roddy's front arm hangs 3px further in than the template's: his sleeves are stored for the template arm (his preset moves that arm in)
def find_existing(cat, n):
    for k, v in E.get(cat, {}).items():
        if v.get('n') == n and str(v.get('src', '')).startswith('v4/'): return int(k)
GMc = lambda cat: GM['mouthOne'] if cat.startswith('mouthOne') else GM['mouth_neutral'] if cat.startswith('mouth') else GM[cat]
import os
PF = json.load(open('piece_fixes.json')) if os.path.exists('piece_fixes.json') else {}
rep = []
for key, pc in P.items():
    cat = pc['cat'] if pc['cat'] != 'torso' else 'collar'; spr = np.array(Image.open(pc['file']).convert('RGBA'))
    tx, ty = pc['x'] + TX_SHIFT.get(key, 0), pc['y']
    if cat.startswith('mouth'):
        m = MEAS['mouth']; u = m['u']; d = m['drawn'][0]; ux = u[0] + (tx - d['x']); uy = u[1] + (ty - d['y'])
    elif cat == 'top':
        ref = CH['darrick_shirt']; u = [13, 2]; ux = u[0] + (tx - ref['x']); uy = u[1] + (ty - ref['y'])
    else:
        m = MEAS[cat]; u = m['u']
        if cat == 'shoe':
            spr = spr[:, ::-1].copy(); d = next(d for d in m['drawn'] if d['sd'] == 'L'); ux = u[0] + (tx - d['x']); uy = u[1] + (ty - d['y'])
        elif pc.get('side') == 'L':
            d = next(d for d in m['drawn'] if d['sd'] == 'L'); ux = u[0] + m['w'] - spr.shape[1] - (tx - d['x']); uy = u[1] + (ty - d['y'])
        elif cat == 'calves':
            d = next(d for d in m['drawn'] if d['sd'] == 'R'); ux = u[0] + (tx - d['x']); uy = u[1] + (ty - d['y'])
        elif cat == 'collar':                         # the drawn collar canvas has a row of padding above the sprite
            d = m['drawn'][0]; ux = u[0] + (tx - d['x']); uy = u[1] + (ty - (d['y'] + 1))
        else:
            d = m['drawn'][0]; ux = u[0] + (tx - d['x']); uy = u[1] + (ty - d['y'])
    if cat == 'brows': i = 4 * BROW_SETS.index(pc['n'].split()[0]) + pc['col']
    elif cat.startswith('mouth'): i = pc['row']
    else:
        i = find_existing(cat, pc['n'])
        if i is None: i = max([len(names.get(cat, []))] + [int(k) + 1 for k in E.get(cat, {})])
    f = f'edits/{cat}_{i}.png'; Image.fromarray(spr).save(f)
    E.setdefault(cat, {})[str(i)] = {'file': pc['file'] if False else f, 'e': [int(ux + GMc(cat)[0] - M), int(uy + GMc(cat)[1] - M)], 'n': pc['n']}
    E[cat][str(i)]['src'] = 'v4/' + key
    pf = PF.get(f'{cat}:{i}')                       # position fixes made in the tool stay
    if pf: E[cat][str(i)]['e'] = [E[cat][str(i)]['e'][0] + pf[0], E[cat][str(i)]['e'][1] + pf[1]]
    rep.append(f"{cat} #{i} {pc['n']} -> e {E[cat][str(i)]['e']}")
for c in E.values():
    for v in c.values():
        if isinstance(v, dict) and v.get('src', '').startswith('v4/'): v['file'] = v['file']
json.dump(E, open('edits.json', 'w'), indent=1); print('\n'.join(r for r in rep if not r.startswith('mouth'))); print(sum(r.startswith('mouth') for r in rep), 'mouth frames')
