#!/usr/bin/env python3
"""Every changed picture between two render folders (render.sh), and whether each change is the far-shoulder fix.
python3 changed.py BEFORE_DIR AFTER_DIR
Today's body (cast_*_o_*, rn_*_o_*) must not change at all. On the new body, a changed picture passes when every changed pixel lies in the box of
the pack's 'bare' field for that body and view (the far-shoulder run-on of a sleeveless top and the pixels against it), is in a 3/4 view, and no
pixel of the figure's outline was added (pixels only go clear or change colour: the fix only takes the spur away)."""
import sys, os, re, json
import numpy as np
from PIL import Image
A, B = sys.argv[1], sys.argv[2]; R = os.path.join(os.path.dirname(os.path.abspath(__file__)), '../../..')
P = json.load(open(os.path.join(R, 'mannequin/body_pack.json')))
info = open(os.path.join(B, 'rnd/info.txt')).read(); looks = {int(m.group(1)): (m.group(2), m.group(3)) for m in re.finditer(r'"(\d+) (\w+)/(\w+) ', info)}
def load(p): return np.array(Image.open(p).convert('RGBA')).astype(int)
def box(body, height, view):
    V = P[body + ('' if height == 'regular' else '|' + height)]['q' if view == 'q' else 'qback']; b = V.get('bare')
    if not b: return None
    x0 = min(b['cut'][0], b['top'][0]); x1 = max(b['cut'][0] + b['cut'][2], b['top'][0] + b['top'][2]); y0 = min(b['cut'][1], b['top'][1]); y1 = max(b['cut'][1] + len(b['cut'][3]), b['top'][1] + len(b['top'][3]))
    return (79 - x1 + 1, y0, 79 - x0 + 1, y1) if view == 'qb' else (x0, y0, x1, y1)     # (3/4 behind is drawn mirrored about column 40)
tot = {'same': 0, 'today changed': 0, 'new: far shoulder': 0, 'new: OTHER': 0}; rows = []
for sub in ('cast', 'rnd'):
    for f in sorted(os.listdir(os.path.join(A, sub))):
        if not f.endswith('.png'): continue
        a, b = load(os.path.join(A, sub, f)), load(os.path.join(B, sub, f)); d = (a != b).any(2)
        if not d.any(): tot['same'] += 1; continue
        m = re.match(r'(?:cast_(\w+?)|rn_(\d+))_([on])_(\w+)\.png', f); name, i, t, view = m.groups(); ys, xs = np.where(d); bb = (int(xs.min()), int(ys.min()), int(xs.max()) + 1, int(ys.max()) + 1)
        if t == 'o': tot['today changed'] += 1; rows.append((f, int(d.sum()), bb, "TODAY'S BODY CHANGED")); continue
        ok = False; bx = None
        if i is not None and view in ('q', 'qb'):
            bx = box(looks[int(i)][0], looks[int(i)][1], view)
            ok = bool(bx) and bb[0] >= bx[0] and bb[1] >= bx[1] and bb[2] <= bx[2] and bb[3] <= bx[3] and not ((a[..., 3] == 0) & (b[..., 3] > 0)).any()
        tot['new: far shoulder' if ok else 'new: OTHER'] += 1; rows.append((f, int(d.sum()), bb, 'far shoulder of a sleeveless top' if ok else 'OTHER (look at it)', int(((a[..., 3] > 0) & (b[..., 3] == 0)).sum())))
for r in rows: print(*r)
print(tot)
