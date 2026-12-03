"""Cut Roddy's PSB layers into template sprites (three greys, fixed colours kept) with their positions.
Positions are puppet coordinates (PSB x - 40). 'psb' = where the piece sits in Roddy's own art,
'fit' = where it sits on the standard template body (head pieces follow the template eyes; torso, hips and legs
are anchored to the template shoulders, waist and ground)."""
import json, numpy as np
from PIL import Image
D = 'roddy/'
L = lambda i: np.array(Image.open(f'{D}L{i}.png').convert('RGBA'))
BOX = {1:(14,33),2:(102,35),3:(82,77),4:(80,77),5:(10,35),6:(70,68),7:(66,34),8:(82,43),9:(73,19),10:(70,77),11:(70,8),12:(73,7),13:(75,26),14:(73,6),15:(72,24),16:(66,33),17:(69,68)}
G_L, G_M, G_D = 224, 144, 64
def greys(a, m):
    """m: {(r,g,b): level 2/1/0 or None to drop}; colours not listed are kept as they are"""
    o = a.copy()
    for c, lv in m.items():
        k = (a[..., 0] == c[0]) & (a[..., 1] == c[1]) & (a[..., 2] == c[2]) & (a[..., 3] > 0)
        if lv is None: o[k] = 0
        else: v = (G_D, G_M, G_L)[lv]; o[k, 0] = v; o[k, 1] = v; o[k, 2] = v
    return o
WHITE = {(250,249,244):2, (222,225,232):1, (192,203,220):1, (154,168,188):0, (139,155,180):0, (57,66,96):0}
SKIN_PINK = {(255,198,173):None, (253,177,145):None, (255,219,204):None, (239,158,123):None, (246,117,122):None, (242,105,112):None}
HAIR = {(129,70,44):2, (111,59,37):1, (87,44,25):0}
def trim(a):
    ys, xs = np.nonzero(a[..., 3]); return a[ys.min():ys.max()+1, xs.min():xs.max()+1], int(xs.min()), int(ys.min())
out = {}
def put(name, a, x, y, cat, fit_d, note=''):
    a, ox, oy = trim(a); f = f'{D}{name}.png'; Image.fromarray(a.astype(np.uint8)).save(f)
    out[name] = dict(cat=cat, file=f, psb=[x + ox, y + oy], fit=[x + ox + fit_d[0], y + oy + fit_d[1]], w=int(a.shape[1]), h=int(a.shape[0]), note=note)
P = lambda i: (BOX[i][0] - 40, BOX[i][1])
HEAD_D = (-2, 3)         # Roddy's eyes -> the template's eyes
TORSO_D = (0, 6)         # Roddy's shoulders -> template shoulders
LEGS_D = (0, -4)         # Roddy's boot soles -> template ground (y 118)
# ---- head ----
put('hair_front', greys(L(14), HAIR), *P(14), 'hair', HEAD_D)
put('hair_back', greys(L(11), HAIR), *P(11), 'hairback', HEAD_D)
st = greys(L(13), {(192,203,220):2, (154,168,188):1, (90,105,136):0, (255,198,173):None, (239,158,123):None})
put('stubble', st, *P(13), 'beard', HEAD_D)
put('glasses3d', greys(L(9), {(255,255,255):2}), *P(9), 'glasses', HEAD_D)
put('earring', greys(L(15), {(254,231,97):2}), *P(15), 'earring', HEAD_D)
# ---- torso ----
put('jacket', greys(greys(L(7), SKIN_PINK), WHITE), *P(7), 'jacket', TORSO_D)
put('glasses_clip', greys(L(8), {(255,255,255):2}), *P(8), 'neckwear', TORSO_D)
put('waist', greys(L(6), WHITE), *P(6), 'hips', TORSO_D, 'belt & buckle keep their colours')
# ---- legs: the two legs are the same drawing, the back one 10px to the right and behind ----
leg = L(10); lx, ly = P(10); bx = P(4)[0] - lx
def legs(rows, fill_boot=False):
    a = leg[rows[0]:rows[1]].copy()
    if fill_boot:                                     # boot-top rows become trouser leg (the boot covers them)
        k = a[..., 3] > 0; r0 = 29 - rows[0]
        sub = a[r0:]; kk = sub[..., 3] > 0
        lum = sub[..., 0].astype(int)
        sub[kk & (lum >= 200), :3] = (250, 249, 244)
    W = leg.shape[1] + bx; c = np.zeros((a.shape[0], W, 4), np.uint8)
    for x0 in (bx, 0):                                # back leg first, front leg over it
        m = a[..., 3] > 0; c[:, x0:x0 + a.shape[1]][m] = a[m]
    return c
put('thighs', greys(legs((0, 21)), WHITE), lx, ly + 0, 'thighs', LEGS_D)
put('calves', greys(legs((22, 39), True), WHITE), lx, ly + 22, 'calves', LEGS_D)
boot = greys(leg[29:46].copy(), {**WHITE, (222,225,232): 2})   # the boots' fill is their main colour
put('boot', boot, lx, ly + 29, 'shoe', LEGS_D, 'front boot; the back one is the same 10px right')
# ---- arms: the front (screen-left) arm, turned from the T-pose to hang down ----
arm = np.rot90(L(5), 1).copy()                      # shoulder at the top, outer side on the left
ax, ay = P(5)                                       # rotated pieces are placed by hand on the template arm below
rows = lambda r0, r1: arm[r0:r1]
put('sleeve_suit', greys(rows(0, 24), WHITE), 0, 0, 'usleeve', (0, 0))
put('sleeve_rolled', greys(rows(24, 31), WHITE), 0, 24, 'lsleeve', (0, 0), 'the rolled cuff; forearm & hand come from the template')
json.dump(out, open(f'{D}pieces.json', 'w'), indent=1)
for k, v in out.items(): print(k, v['cat'], v['w'], 'x', v['h'], 'psb', v['psb'], 'fit', v['fit'], v['note'])
