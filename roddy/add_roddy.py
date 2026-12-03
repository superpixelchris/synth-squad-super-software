"""Add Roddy's pieces to the template as new variants (and new slots for back hair, earring and jacket).
Usage: python3 roddy/add_roddy.py <measurements.json>   (reference variant positions measured in the current tool)"""
import json, sys, numpy as np
from PIL import Image
P = json.load(open('roddy/pieces.json')); MEAS = json.load(open(sys.argv[1])); L = json.load(open('layout2.json'))
GM, M = L['groupmin'], L['margin']
E = json.load(open('edits.json'))
names = {s['cat']: s['names'] for sh in L['layout'].values() for s in sh['sections'] if s.get('cat')}
HEAD = MEAS['_head']
# where each piece goes on the standard body (sprite top-left, as drawn on screen), and its one-word name
NEW = {  # piece: (cat, name, target x, target y, side measured)
 'hair_front':    ('hair', 'Feathered', None, None, None),
 'stubble':       ('beard', 'Shadow', None, None, None),
 'glasses3d':     ('glasses', '3D', None, None, None),
 'glasses_clip':  ('neckwear', 'Clipped', None, None, None),
 'waist':         ('hips', 'Suit', None, None, None),
 'thighs':        ('thighs', 'Suit', None, None, None),
 'calves':        ('calves', 'Suit', None, None, None),
 'boot':          ('shoe', 'Tall', None, None, None),
 'sleeve_suit':   ('usleeve', 'Suit', 22, 42, 'L'),
 'sleeve_rolled': ('lsleeve', 'Rolled', 21, 66, 'L'),
}
report = []
for piece, (cat, nm, tx, ty, side) in NEW.items():
    pc = P[piece]; spr = np.array(Image.open(pc['file']).convert('RGBA'))
    if tx is None: tx, ty = pc['fit']
    m = MEAS[cat]; u = m['u']; w_new = spr.shape[1]
    if cat == 'shoe':                                  # both feet drawn mirrored: the sheet holds the mirror image
        spr = spr[:, ::-1].copy()
        R = next(d for d in m['drawn'] if d['sd'] == 'R')
        tx_r = tx + 11                                 # the template draws the back shoe 11px right of the front one
        ux = u[0] + (tx_r - R['x']); uy = u[1] + (ty - R['y'])
    elif cat == 'calves':                              # measured on the left half, which is moved 1px by the template's side move
        Ld = next(d for d in m['drawn'] if d['sd'] == 'L'); ux = u[0] + (tx - (Ld['x'] - 1)); uy = u[1] + (ty - Ld['y'])
    else:
        d = next(d for d in m['drawn'] if d['sd'] in ((side,) if side else (None, 'L')))
        if side == 'L':                                # the left copy is the mirror of the sheet sprite about the body's axis
            ux = u[0] + m['w'] - w_new - (tx - d['x'])
        else: ux = u[0] + (tx - d['x'])
        uy = u[1] + (ty - d['y'])
    i = len(names[cat]); e = [ux + GM[cat][0] - M, uy + GM[cat][1] - M]
    f = f'edits/{cat}_{i}.png'; Image.fromarray(spr).save(f)
    E.setdefault(cat, {})[str(i)] = {'file': f, 'e': e, 'n': nm}
    report.append(f'{cat} #{i + 1} {nm}: target {tx},{ty} e {e}')
# brand-new categories: one variant each at e = 0,0; the slot's default position puts it in place
for piece, cat, nm in (('hair_back', 'hairback', 'Mullet'), ('earring', 'earring', 'Letter'), ('jacket', 'jacket', 'Suit')):
    pc = P[piece]; f = f'edits/{cat}_0.png'; Image.open(pc['file']).save(f)
    E[cat] = {'0': {'file': f, 'e': [0, 0], 'n': nm}}
json.dump(E, open('edits.json', 'w'), indent=1)
# slots
D = json.load(open('defaults.json')); S = D['slots']; ids = [s['id'] for s in S]
if 'hairback' not in ids:
    hair = next(s for s in S if s['id'] == 'hair')
    hb = dict(hair, id='hairback', name='Back hair', cat='hairback', a=0, role='hairback', x=P['hair_back']['fit'][0] - HEAD[0], y=P['hair_back']['fit'][1] - HEAD[1])
    S.insert(ids.index('ear'), hb); ids = [s['id'] for s in S]
    er = dict(id='earring', name='Earring', cat='earring', g='head', a=-1, color='#fee761', tint='smart', strength=1, vis=True, link=None, linked=False,
              pair=False, x=P['earring']['fit'][0] - HEAD[0], y=P['earring']['fit'][1] - HEAD[1], axis=0, spread=0)
    S.insert(ids.index('nosering') + 1, er); ids = [s['id'] for s in S]
    jk = dict(id='jacket', name='Jacket', cat='jacket', g='body', a=-1, color='#faf9f4', tint='smart', strength=1, vis=True, link=None, linked=False,
              pair=False, x=P['jacket']['fit'][0], y=P['jacket']['fit'][1], axis=0, spread=0)
    S.insert(ids.index('hood') + 1, jk)
    json.dump(D, open('defaults.json', 'w'))
print('\n'.join(report))
