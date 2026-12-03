"""Add Charles's pieces to the template, and move four tops into the jacket class (with their body versions).
Positions use measurements of reference variants in the current tool (charles/meas.json)."""
import json, numpy as np
from PIL import Image
P = json.load(open('charles/pieces.json')); MEAS = json.load(open('charles/meas.json')); L = json.load(open('layout2.json'))
GM, M = L['groupmin'], L['margin']; E = json.load(open('edits.json'))
secs = {s['cat']: s for sh in L['layout'].values() for s in sh['sections'] if s.get('cat')}
count = {c: len(s['names']) for c, s in secs.items()}
def e_of(cat, ux, uy): return [int(ux + GM[cat][0] - M), int(uy + GM[cat][1] - M)]
rep = []
# ---------------- Charles's pieces ----------------
nxt = dict(count)
for key, pc in P.items():
    cat = pc['cat']; spr = np.array(Image.open(pc['file']).convert('RGBA')); m = MEAS[cat]; u = m['u']; tx, ty = pc['x'], pc['y']
    if cat == 'shoe':                                        # the sheet holds the mirror image; pc is the back (R) shoe
        spr = spr[:, ::-1].copy(); R = next(d for d in m['drawn'] if d['sd'] == 'R')
        ux = u[0] + (tx - R['x']); uy = u[1] + (ty - R['y'])
    elif pc.get('side') == 'L':                              # left copy: position mirrored about the body's axis
        d = next(d for d in m['drawn'] if d['sd'] == 'L'); ux = u[0] + m['w'] - spr.shape[1] - (tx - d['x']); uy = u[1] + (ty - d['y'])
    else:
        d = m['drawn'][0]; ux = u[0] + (tx - d['x']); uy = u[1] + (ty - d['y'])
    i = 8 + pc['col'] if cat == 'brows' else nxt[cat]
    if cat != 'brows': nxt[cat] += 1
    f = f'edits/{cat}_{i}.png'; Image.fromarray(spr).save(f)
    E.setdefault(cat, {})[str(i)] = {'file': f, 'e': e_of(cat, ux, uy), 'n': pc['n']}
    rep.append(f"{cat} #{i + 1} {pc['n']} -> e {E[cat][str(i)]['e']}")
# ---------------- tops that become jackets ----------------
sh = np.array(Image.open('out/torso.png').convert('RGBA'))
mt, mj = MEAS['top'], MEAS['jacket']
MOVE = [('Utility', 'Denim'), ('Waistcoat', 'Waistcoat'), ('Vest', 'Vest'), ('Jacket', 'Zipup')]
moved = {}
for old, new in MOVE:
    ti = secs['top']['names'].index(old); ji = nxt['jacket']; nxt['jacket'] += 1; moved[old] = [ti, ji, new]
    for suf in ('', '_thin', '_big', '_preg'):
        s = secs['top' + suf]; x0, y0 = s['x'] + (ti % s['cols']) * s['cw'], s['y'] + (ti // s['cols']) * s['ch']
        cell = sh[y0:y0 + s['ch'], x0:x0 + s['cw']]; ys, xs = np.nonzero(cell[..., 3])
        spr = cell[ys.min():ys.max() + 1, xs.min():xs.max() + 1]; ut = [int(xs.min()), int(ys.min())]
        sx = mt['drawn'][0]['x'] + ut[0] - mt['u'][0]; sy = mt['drawn'][0]['y'] + ut[1] - mt['u'][1]      # where it shows on screen
        ux = mj['u'][0] + sx - mj['drawn'][0]['x']; uy = mj['u'][1] + sy - mj['drawn'][0]['y']
        f = f'edits/jacket{suf}_{ji}.png'; Image.fromarray(spr).save(f)
        E.setdefault('jacket' + suf, {})[str(ji)] = {'file': f, 'e': e_of('jacket' + suf, ux, uy), 'n': new}
        E.setdefault('top' + suf, {})[str(ti)] = {'deleted': True}
    rep.append(f'top #{ti + 1} {old} -> jacket #{ji + 1} {new}')
json.dump(E, open('edits.json', 'w'), indent=1)
json.dump(moved, open('charles/moved.json', 'w'))
print('\n'.join(rep))
