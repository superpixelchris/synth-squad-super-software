"""Add Frank's pieces to the template (edits.json + names), positions from measurements of reference variants (frank/meas.json).
Body pieces are drawn for the short body: listed in native_short.json so the tool uses them as drawn on a short puppet."""
import json, numpy as np
from PIL import Image
P = {**json.load(open('frank/pieces.json')), **{'f2_' + k: v for k, v in json.load(open('frank2/pieces.json')).items()}, **json.load(open('chars/pieces.json'))}; LAST = ['lauren_shorts', 'lauren_thighs', 'lauren_calves']; P = {**{k: v for k, v in P.items() if k not in LAST}, **{k: P[k] for k in LAST if k in P}}   # Lauren's shorts and bare legs go after the full trouser sets so hips/thighs/calves indexes line up (and form her own set)
MEAS = json.load(open('frank/meas.json')); L = json.load(open('layout2.json'))
GM, M = L['groupmin'], L['margin']; E = json.load(open('edits.json'))
secs = {s['cat']: s for sh in L['layout'].values() for s in sh['sections'] if s.get('cat')}
count = {c: len(s['names']) for c, s in secs.items()}
GMc = lambda cat: GM['lids'] if cat == 'lidsF' else GM.get(cat, [0, 0]) if cat in ('cape', 'mantle') else GM.get(cat) or (GM['mouthOne'] if cat.startswith('mouthOne') else GM['mouth_neutral'])
def e_of(cat, ux, uy): g = GMc(cat); return [int(ux + g[0] - M), int(uy + g[1] - M)]
rep = []; nxt = dict(count); short = set()
for key, pc in P.items():
    cat = pc['cat']; spr = np.array(Image.open(pc['file']).convert('RGBA')); tx, ty = pc['x'], pc['y']
    if cat in ('cape', 'mantle'):                              # new parts: their slot sits at 0,0, so a piece's position is where it is drawn
        i = nxt.get(cat, 0); nxt[cat] = i + 1; f = f'edits/{cat}_{i}.png'; Image.fromarray(spr).save(f)
        E.setdefault(cat, {})[str(i)] = {'file': f, 'e': [tx, ty], 'n': pc['n']}; rep.append(f"{cat} #{i + 1} {pc['n']} -> e {[tx, ty]}"); continue
    m = MEAS['mouth'] if cat.startswith('mouth') else MEAS['lids'] if cat == 'lidsF' else MEAS[cat]; u = m['u']
    if cat == 'shoe':                                         # drawn flipped on both feet: store the mirror image, place by the front (L) foot
        spr = spr[:, ::-1].copy(); d = next(d for d in m['drawn'] if d['sd'] == 'L'); ux = u[0] + (tx - d['x']); uy = u[1] + (ty - d['y'])
    elif pc.get('side') == 'L':                               # left copy: position mirrored about the body's axis
        d = next(d for d in m['drawn'] if d['sd'] == 'L'); ux = u[0] + m['w'] - spr.shape[1] - (tx - d['x']); uy = u[1] + (ty - d['y'])
    else:
        d = m['drawn'][0]; ux = u[0] + (tx - d['x']); uy = u[1] + (ty - d['y'])
    if cat == 'brows': i = 4 * ['Thick', 'Thin', 'Old', 'Frank', 'Timi', 'Lauren', 'Darrick'].index(pc['n'].split()[0]) + pc['col']
    elif cat.startswith('mouth') or cat == 'lidsF': i = pc['row']
    else: i = nxt[cat]; nxt[cat] += 1
    f = f'edits/{cat}_{i}.png'; Image.fromarray(spr).save(f)
    E.setdefault(cat, {})[str(i)] = {'file': f, 'e': e_of(cat, ux, uy), 'n': pc['n']}
    if pc.get('short'): short.add(('hips' if cat in ('thighs', 'calves') else cat) + ':' + pc['n'])
    rep.append(f"{cat} #{i + 1} {pc['n']} -> e {E[cat][str(i)]['e']}")
json.dump(E, open('edits.json', 'w'), indent=1)
json.dump(sorted(short), open('native_short.json', 'w'))
print('\n'.join(r for r in rep if not r.startswith('mouth'))); print(len([r for r in rep if r.startswith('mouth')]), 'mouth frames'); print(sorted(short))
