"""Extra necklines on Sophia's busty bodice: the dress's own shape and shading, carried up over the shoulders
(her torso's outline), with a neck hole cut and outlined. All in the three greys, so they recolour like any top."""
import json, numpy as np
from PIL import Image
P = json.load(open('pieces.json'))
L_, M_, D_ = 224, 144, 64
d = P['s_dress']; t = P['s_torso']
X0, Y0 = min(d['x'], t['x']), t['y']; W = max(d['x'] + d['w'], t['x'] + t['w']) - X0; H = d['y'] + d['h'] - Y0
A = np.zeros((H, W, 4), np.uint8)
dr = np.array(Image.open('/home/claude/rig/' + d['file'])); tr = np.array(Image.open('/home/claude/rig/' + t['file']))
sil = np.zeros((H, W), bool)
ty0, tx0 = t['y'] - Y0, t['x'] - X0; dy0, dx0 = d['y'] - Y0, d['x'] - X0
top_rows = d['y'] - t['y'] + 13                          # torso rows down to under the bust: shoulders and chest
sil[ty0:ty0 + top_rows, tx0:tx0 + t['w']] |= tr[:top_rows, :, 3] > 0
sil[dy0:dy0 + d['h'], dx0:dx0 + d['w']] |= dr[..., 3] > 0
A[sil] = (L_, L_, L_, 255)
dm = np.zeros((H, W, 4), np.uint8); dm[dy0:dy0 + d['h'], dx0:dx0 + d['w']] = dr
inner = (dm[..., 3] > 0) & (dm[..., 0] == M_)           # the bodice's own shading (under the bust, the flare)
A[inner] = (M_, M_, M_, 255)
def outline(m):
    e = np.zeros_like(m)
    for oy, ox in ((0, 1), (0, -1), (1, 0), (-1, 0)):
        sh = np.zeros_like(m); ys = slice(max(0, oy), H + min(0, oy)); yd = slice(max(0, -oy), H + min(0, -oy))
        xs = slice(max(0, ox), W + min(0, ox)); xd = slice(max(0, -ox), W + min(0, -ox)); sh[yd, xd] = m[ys, xs]; e |= m & ~sh
    return e
# the far side keeps the dress's own side shading (its left columns)
A[outline(sil)] = (D_, D_, D_, 255)
cx = 13 + dx0                                            # the bodice's centre line (between the cups)
def cut(name, hole):
    o = A.copy(); m = sil & ~hole; o[~m] = 0; o[outline(m)] = (D_, D_, D_, 255)
    # a soft shadow inside the neckline's lower edge
    e = outline(m); below = np.zeros_like(e); below[1:] = e[:-1]; o[below & m & ~e & (o[..., 0] == L_)] = (M_, M_, M_, 255)
    ys, xs = np.nonzero(o[..., 3]); o = o[ys.min():ys.max() + 1, xs.min():xs.max() + 1]
    return o, X0 + int(xs.min()), Y0 + int(ys.min())
yy, xx = np.mgrid[0:H, 0:W]
SHAPES = {
 'Crew':   (np.abs(xx - cx) <= 3) & (yy <= 1) | (np.abs(xx - cx) <= 2) & (yy == 2),
 'Scoop':  ((xx - cx) ** 2 / 42.0 + (yy + 1) ** 2 / 121.0 <= 1),
 'V-neck': (np.abs(xx - cx) <= (13 - yy) * 0.5) & (yy <= 13),
 'Square': (np.abs(xx - cx) <= 5) & (yy <= 7),
}
out = {}
for nm, hole in SHAPES.items():
    o, x, y = cut(nm, hole); f = f'v4/out/s_neck_{nm.lower().replace("-", "")}.png'; Image.fromarray(o).save('/home/claude/rig/' + f)
    out['s_neck_' + nm] = dict(cat='top', n='Busty ' + nm.lower(), file=f, x=x, y=y, w=int(o.shape[1]), h=int(o.shape[0]), colors=None)
P.update(out); json.dump(P, open('pieces.json', 'w'), indent=1)
print({k: (v['x'], v['y'], v['w'], v['h']) for k, v in out.items()})
