"""Frank's second file (the large T-pose master): the slicked-back hair, the white suit, the music-shed outfit and two
more shirts. These are drawn on the template's regular body, so they are regular pieces (a short Frank gets them shortened).
Head pieces: as his first file (this file + (-41, +5)). Torso and hips: shoulders on the template shoulders (+8 down).
Legs: the back leg drawing, twice (front one 10 to the left), knee on the template knee. Arms: turned from the T-pose to hang."""
import pickle, json, numpy as np
from PIL import Image
W, H, root = pickle.load(open('frank2/tree.pkl', 'rb')); S = 40
G = (64, 144, 224); HI = (248, 248, 248)
def leaves(n):
    for c in n['children']:
        if c.get('group'): yield from leaves(c)
        elif 'img' in c: yield c
def layer(name, under=None):
    g = root
    if under:
        def fg(n):
            for c in n['children']:
                if c.get('group'):
                    if c['name'] == under: return c
                    r = fg(c)
                    if r: return r
        g = fg(root)
    l = next(l for l in leaves(g) if l['name'] == name); a = l['img'][::S, ::S].copy(); return a, l['rect'][1] // S, l['rect'][0] // S
def rgb(a, c): return (a[..., 0] == c[0]) & (a[..., 1] == c[1]) & (a[..., 2] == c[2]) & (a[..., 3] > 0)
def greys(a, m):
    o = np.zeros_like(a); done = np.zeros(a.shape[:2], bool)
    for c, lv in m.items():
        k = rgb(a, c); done |= k
        if lv is None: continue
        o[k, :3] = lv if isinstance(lv, tuple) else G[lv]; o[k, 3] = 255
    left = (a[..., 3] > 0) & ~done
    if left.any(): print('  unmapped colours kept:', {tuple(int(v) for v in p[:3]) for p in a[left]})
    o[left] = a[left]; return o
def trim(a, x, y):
    ys, xs = np.nonzero(a[..., 3]); return a[ys.min():ys.max() + 1, xs.min():xs.max() + 1], x + int(xs.min()), y + int(ys.min())
out = {}
def put(name, a, x, y, cat, n, **kw):
    a, x, y = trim(a, x, y); f = f'frank2/{name}.png'; Image.fromarray(a.astype(np.uint8)).save(f)
    out[name] = dict(cat=cat, n=n, file=f, x=int(x), y=int(y), w=int(a.shape[1]), h=int(a.shape[0]), **kw)
    print(f'{name:14s} {cat:9s} {n:16s} at {x},{y} size {a.shape[1]}x{a.shape[0]}')
HD = (-41, 5); TD = (-42, 8)
SKIN = [(255,198,173), (253,177,145), (239,158,123), (252,178,146), (244,158,118), (255,211,196), (255,191,165), (249,173,141)]
DROP_SKIN = {}   # the skin at an open neckline is kept as drawn (the neck piece doesn't reach that far down)
WHITE = {(255,255,255):2, (250,249,244):2, (222,225,232):1, (192,203,220):1, (154,168,188):0, (139,155,180):0}
BLUE = {(199,223,255):2, (173,200,240):1, (156,186,231):0, (246,247,249):HI, (213,220,231):HI, (154,168,188):0}
TAN = {(232,183,150):2, (234,189,159):HI, (222,162,124):1, (194,133,105):0, (254,231,97):(254,231,97)}
RED = {(225,55,69):2, (178,36,51):1, (144,23,14):0, (128,24,15):0, (244,210,62):(244,210,62)}
HAIR = {(245,128,24):0, (247,140,74):1, (247,148,99):2}
# ---- the slicked-back hair, off his 'old' head ----
a, x, y = layer('Frank_headold'); hm = np.zeros(a.shape[:2], bool)
for c in HAIR: hm |= rgb(a, c)
h = a.copy(); h[~hm] = 0; put('hair_slick', greys(h, HAIR), x + HD[0], y + HD[1], 'hair', 'Slicked back')
# ---- torsos: a top, and a jacket split off by colour (the top filled in under it) ----
def fill(a, base_rgb, outline_rgb, keep):
    """the whole torso silhouette in the top's colour: its own pixels kept, the rest base, the edge outline"""
    o = a.copy(); sil = a[..., 3] > 0; mine = np.zeros(sil.shape, bool)
    for c in keep: mine |= rgb(a, c)
    o[sil & ~mine] = (*base_rgb, 255)
    edge = np.zeros_like(sil)
    for dy, dx in ((0, 1), (0, -1), (1, 0), (-1, 0)):
        sh = np.roll(np.roll(sil, dy, 0), dx, 1)
        if dy == 1: sh[0] = False
        if dy == -1: sh[-1] = False
        if dx == 1: sh[:, 0] = False
        if dx == -1: sh[:, -1] = False
        edge |= sil & ~sh
    o[edge & ~mine] = (*outline_rgb, 255); return o
a, x, y = layer('Frank_torso_suit')
jk = a.copy(); jm = np.zeros(a.shape[:2], bool)
for c in WHITE: jm |= rgb(a, c)
jk[~jm] = 0; put('suit_jacket', greys(jk, WHITE), x + TD[0], y + TD[1], 'jacket', 'Frank suit')
tee = fill(a, (246,117,122), (242,105,112), [(246,117,122), (242,105,112)] + SKIN)
put('suit_tee', greys(tee, {(246,117,122):2, (242,105,112):1, **DROP_SKIN}), x + TD[0], y + TD[1], 'top', 'Suit tee')
a, x, y = layer('Frank_Torso_music_shed')
wc = a.copy(); wm = np.zeros(a.shape[:2], bool)
for c in RED: wm |= rgb(a, c)
wc[~wm] = 0; put('waistcoat', greys(wc, RED), x + TD[0], y + TD[1], 'jacket', 'Shed waistcoat')
us = fill(a, (255,255,255), (192,203,220), [(255,255,255), (222,225,232)] + SKIN)
put('undershirt', greys(us, {**WHITE, **DROP_SKIN}), x + TD[0], y + TD[1], 'top', 'Undershirt')
for nm, label in (('Frank_torso_shirt', 'Braces shirt'), ('Frank_torso_casual', 'Casual shirt')):
    a, x, y = layer(nm); put(label.split()[0].lower(), greys(a, {**BLUE, **DROP_SKIN, (229,56,68):(229,56,68), (162,38,51):(162,38,51)}), x + TD[0], y + TD[1], 'top', label)
# ---- hips and legs ----
for nm, label, m in (('Frank_waist_80s_suit', 'Frank suit', WHITE), ('Frank_waist_shed', 'Chinos', TAN)):
    a, x, y = layer(nm); put('hips_' + label.split()[-1].lower(), greys(a, m), x + TD[0], y + TD[1], 'hips', label)
def twolegs(a, gap=10):
    h, w = a.shape[:2]; o = np.zeros((h, w + gap, 4), np.uint8)
    for x0 in (gap, 0):
        m = a[..., 3] > 0; o[:, x0:x0 + w][m] = a[m]
    return o
for kind, label, m in (('suit', 'Frank suit', WHITE), ('shed', 'Chinos', TAN)):
    a, x, y = layer(f'Frank_thigh_{kind}'); a, x, y = trim(a, x, y); put(f'thighs_{kind}', greys(twolegs(a), m), 29, 81, 'thighs', label)
    a, x, y = layer(f'Frank_calf_{kind}'); a, x, y = trim(a, x, y); put(f'calves_{kind}', greys(twolegs(a), m), 29, 97, 'calves', label)
# ---- sleeves: the front (screen-left) arm turned from the T-pose to hang down, on the template arm ----
def arm(name, m, keep=None, rows=None):
    a, x, y = layer(name, 'toparm_front' if 'top' in name else 'bottomarm_front'); a, x, y = trim(a, x, y); r = np.rot90(a, 1).copy()
    if keep is not None:
        k = np.zeros(r.shape[:2], bool)
        for c in keep: k |= rgb(r, c)
        r[~k] = 0
    if rows and r.shape[0] > rows:                         # long sleeves trimmed to the template arm: rows out of the middle
        cut = r.shape[0] - rows; mid = r.shape[0] // 2; r = np.concatenate([r[:mid - cut // 2], r[mid - cut // 2 + cut:]])
    return greys(r, m)
put('us_suit', arm('Frank_suit_top_arm_front', WHITE, rows=18), 22, 43, 'usleeve', 'Frank suit', side='L')
put('ls_suit', arm('Frank_suit_bottom_arm_front', WHITE), 22, 61, 'lsleeve', 'Frank suit', side='L')
put('us_shed', arm('Frank_shed_top_arm', WHITE, keep=list(WHITE)), 22, 43, 'usleeve', 'Shed tee', side='L')
put('us_shirt', arm('Frank_shirt_top_arm', BLUE, rows=18), 22, 43, 'usleeve', 'Frank shirt', side='L')
put('ls_cuff', arm('Frank_shirt_bottom_arm', BLUE), 22, 61, 'lsleeve', 'Frank cuff', side='L')
put('ls_rolled', arm('Frank_casual_bottom_arm', BLUE, keep=list(BLUE)), 22, 61, 'lsleeve', 'Frank rolled', side='L')
json.dump(out, open('frank2/pieces.json', 'w'), indent=1)
