"""Cut Charles's PSB (drawn 40x: every art pixel is a 40x40 block) into template sprites at 1x, in the three greys,
with the screen position each goes to on the standard template body. Head pieces follow the template eyes (+13,+1);
body pieces are moved +13 across and stretched down to the template's shoulder / knee / ground lines."""
import pickle, json, numpy as np
from PIL import Image
W, H, root = pickle.load(open('charles/tree.pkl', 'rb')); S = 40
G = (64, 144, 224)
def find(node, name):
    for c in node['children']:
        if c.get('name') == name: return c
        if c.get('group'):
            r = find(c, name)
            if r: return r
def layer(group, name, inside=None):
    g = find(root, group)
    if inside: g = find(g, inside)
    def walk(n):
        for c in n['children']:
            if c.get('group'):
                r = walk(c)
                if r is not None: return r
            elif c['name'] == name and 'img' in c: return c
    l = walk(g); a = l['img'][::S, ::S].copy(); t, lf = l['rect'][0] // S, l['rect'][1] // S
    return a, lf, t
def greys(a, m):
    o = np.zeros_like(a); done = np.zeros(a.shape[:2], bool)
    for c, lv in m.items():
        k = (a[..., 0] == c[0]) & (a[..., 1] == c[1]) & (a[..., 2] == c[2]) & (a[..., 3] > 0); done |= k
        if lv is not None: o[k, :3] = G[lv]; o[k, 3] = 255
    left = (a[..., 3] > 0) & ~done
    if left.any(): print('  unmapped colours kept:', {tuple(int(v) for v in p[:3]) for p in a[left]})
    o[left] = a[left]
    return o
def trim(a, x, y):
    ys, xs = np.nonzero(a[..., 3]); return a[ys.min():ys.max() + 1, xs.min():xs.max() + 1], x + int(xs.min()), y + int(ys.min())
# vertical map for the body: Charles row -> template row (neck, shoulders, knee, ground)
LM = [(32, 34), (38, 41), (88, 100), (106, 117)]
def vmap(y):
    for (a, A), (b, B) in zip(LM, LM[1:]):
        if y <= b: return A + (y - a) * (B - A) / (b - a)
    return LM[-1][1] + (y - LM[-1][0])
def stretch(a, y0, y1t=None, top=None):
    """resample rows so source rows y0..y0+h-1 land on template rows vmap(y0)..vmap(y_end) (or top..top+n-1)"""
    h = a.shape[0]; T0 = round(vmap(y0)) if top is None else top
    T1 = round(vmap(y0 + h - 1)) if y1t is None else y1t
    n = T1 - T0 + 1; rows = [min(h - 1, max(0, round((k + 0.5) * h / n - 0.5))) for k in range(n)]
    return a[rows], T0
out = {}
def put(name, a, x, y, cat, n, **kw):
    a, x, y = trim(a, x, y); f = f'charles/{name}.png'; Image.fromarray(a.astype(np.uint8)).save(f)
    out[name] = dict(cat=cat, n=n, file=f, x=int(x), y=int(y), w=int(a.shape[1]), h=int(a.shape[0]), **kw)
    print(f'{name:10s} {cat:9s} {n:10s} at {x},{y} size {a.shape[1]}x{a.shape[0]}')
HD = (13, 1)
# ---- head ----
a, x, y = layer('Side view', 'Layer 16', '+hat')
put('hat', greys(a, {(99,199,77):2, (59,129,59):2, (25,60,49):1, (29,25,22):0}), x + HD[0], y + HD[1], 'hat', 'Docker')
a, x, y = layer('Side view', 'Layer 17', '+hair')
put('hair', greys(a, {(192,203,220):2, (139,155,180):1, (90,105,136):0}), x + HD[0], y + HD[1], 'hair', 'Tufts')
a, x, y = layer('Side view', 'head old')
BEARD = {(192,203,220):2, (222,225,232):2, (154,168,188):1, (139,155,180):0}
SKIN = {(255,211,196):2, (255,219,204):2, (255,191,165):1, (253,177,145):0}
bm = np.zeros(a.shape[:2], bool)
for c in BEARD: bm |= (a[..., 0] == c[0]) & (a[..., 1] == c[1]) & (a[..., 2] == c[2]) & (a[..., 3] > 0)
beard = a.copy(); beard[~bm] = 0
put('beard', greys(beard, BEARD), x + HD[0], y + HD[1], 'beard', 'Grizzled')
head = a.copy(); head[bm] = (255, 211, 196, 255)                 # the jaw under the beard becomes skin...
al = head[..., 3] > 0; edge = np.zeros_like(al)
for dy, dx in ((0, 1), (0, -1), (1, 0), (-1, 0)):
    sh = np.roll(np.roll(al, dy, 0), dx, 1)
    if dy == 1: sh[0] = False
    if dy == -1: sh[-1] = False
    if dx == 1: sh[:, 0] = False
    if dx == -1: sh[:, -1] = False
    edge |= al & ~sh
head[bm & edge] = (255, 191, 165, 255)                            # ...with a soft edge where the beard was the outline
head[11:16, 0:2] = 0; head[11:16, 24] = 0                          # ear nubs: the template's ears are used instead
put('head', greys(head, SKIN), x + HD[0], y + HD[1], 'head', 'Aged')
a, x, y = layer('Side view', 'Layer 19', '+Nose')
put('nose', greys(a, {(255,211,196):2, (255,219,204):2, (253,177,145):0, (249,173,141):0}), x + HD[0], y + HD[1], 'nose', 'Craggy')
a, x, y = layer('Side view', 'blemishes')
put('marks', greys(a, {(255,191,165):1}), x + HD[0], y + HD[1], 'feature', 'Crowsfeet')
for k, nm in enumerate(['Angry', 'Worried', 'Normal', 'Sarcastic']):     # brows: columns angry / worried / neutral / skeptical
    a, x, y = layer('Side view', nm, 'Old')
    cols = {tuple(int(v) for v in p[:3]) for p in a[a[..., 3] > 0]}
    lum = sorted(cols, key=lambda c: -sum(c)); m = {c: (2 if i == 0 else 1 if i == 1 else 0) for i, c in enumerate(lum)}
    put(f'brow{k}', greys(a, m), x + HD[0], y + HD[1], 'brows', 'Old ' + ['angry', 'worried', 'neutral', 'skeptical'][k], col=k)
# ---- body ----
COAT = {(215,118,67):2, (177,97,62):1, (151,76,53):0, (255,198,173):None}
a, x, y = layer('Body side', 'Layer 4', 'jacket'); r, T = stretch(a, y)
put('coat', greys(r, COAT), x + 13, T, 'jacket', 'Longcoat')
a, x, y = layer('Body side', 'Layer 6', 'neckwear'); r, T = stretch(a, y)
put('scarf', greys(r, {(250,249,244):2, (222,225,232):1, (192,203,220):0}), x + 13, T, 'neckwear', 'Muffler')
# sleeves: the front (screen-left) arm, fitted to the template's long sleeves (upper 43..60, lower 58..74)
a, x, y = layer('Body side', 'Layer 7', '+toparm_front'); a, x, y = trim(a, x, y); r, T = stretch(a, y, 60, 43)
put('usleeve', greys(r, COAT), x + 13, T, 'usleeve', 'Coat', side='L')
a, x, y = layer('Body side', 'Layer 8', '+bottomarm_front'); a, x, y = trim(a, x, y); r, T = stretch(a, y, 74, 58)
put('lsleeve', greys(r, COAT), x + 13, T, 'lsleeve', 'Coat', side='L')
# shoes: the front boot, sole on the template ground (117)
a, x, y = layer('Body side', 'Layer 522', 'foot_front'); a, x, y = trim(a, x, y)
put('shoe', greys(a, {(87,44,25):2, (72,39,25):1, (67,36,25):1, (59,30,17):1}), x + 13, 117 - a.shape[0] + 1, 'shoe', 'Flats')
json.dump(out, open('pieces.json', 'w'), indent=1)
