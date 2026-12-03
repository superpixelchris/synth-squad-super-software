# edge.py : outer-edge pixels (opaque, touching a clear pixel 4-way in both builds) whose colour got lighter (outline lost) or darker (outline gained), main -> branch
import os, sys, json, collections, numpy as np
from PIL import Image
R = os.path.dirname(os.path.abspath(__file__)) + '/..'
rows = json.load(open(R + '/cmp.json')); out = []
lum = lambda a: a[..., 0] * 0.299 + a[..., 1] * 0.587 + a[..., 2] * 0.114
def edge(al):
    p = np.pad(al, 1); return al & ~(p[:-2, 1:-1] & p[2:, 1:-1] & p[1:-1, :-2] & p[1:-1, 2:])
for r in rows:
    if not r['n'] or r['v'] not in ('3', '4'): continue
    a = np.asarray(Image.open(f"{R}/main/{r['f']}").convert('RGBA')).astype(float); b = np.asarray(Image.open(f"{R}/br/{r['f']}").convert('RGBA')).astype(float)
    oa, ob = a[..., 3] > 127, b[..., 3] > 127; e = edge(oa) & edge(ob)
    dl = lum(b) - lum(a)
    lost = e & (dl > 12); gain = e & (dl < -12)
    if lost.any() or gain.any(): out.append((r['f'], int(lost.sum()), int(gain.sum()), [(int(y), int(x)) for y, x in zip(*np.nonzero(lost))][:6]))
out.sort(key=lambda t: -t[1])
print('pictures with outer-edge pixels lighter in branch:', sum(1 for o in out if o[1]), ' darker:', sum(1 for o in out if o[2]))
for o in out: print(o)
