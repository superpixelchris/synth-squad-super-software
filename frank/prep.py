"""Cut Frank's PSB (40x blocks) into template sprites in the three greys.
Head pieces: the template's regular head position (PSB + (13, 1), as Charles); the short body moves them down itself.
Body pieces: drawn for the short body, placed as drawn (PSB + (13, 15): his soles on the template ground, row 117)."""
import pickle, json, numpy as np
from PIL import Image
W, H, root = pickle.load(open('frank/tree.pkl', 'rb')); S = 40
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
def rgb(a, c): return (a[..., 0] == c[0]) & (a[..., 1] == c[1]) & (a[..., 2] == c[2]) & (a[..., 3] > 0)
def greys(a, m, keep=None):
    o = np.zeros_like(a); done = np.zeros(a.shape[:2], bool)
    for c, lv in m.items():
        k = rgb(a, c); done |= k
        if lv is None: continue
        if isinstance(lv, tuple): o[k, :3] = lv; o[k, 3] = 255
        else: o[k, :3] = G[lv]; o[k, 3] = 255
    left = (a[..., 3] > 0) & ~done
    if left.any(): print('  unmapped colours kept:', {tuple(int(v) for v in p[:3]) for p in a[left]})
    o[left] = a[left]
    return o
def trim(a, x, y):
    ys, xs = np.nonzero(a[..., 3]); return a[ys.min():ys.max() + 1, xs.min():xs.max() + 1], x + int(xs.min()), y + int(ys.min())
out = {}
def put(name, a, x, y, cat, n, **kw):
    a, x, y = trim(a, x, y); f = f'frank/{name}.png'; Image.fromarray(a.astype(np.uint8)).save(f)
    out[name] = dict(cat=cat, n=n, file=f, x=int(x), y=int(y), w=int(a.shape[1]), h=int(a.shape[0]), **kw)
    print(f'{name:12s} {cat:14s} {n:16s} at {x},{y} size {a.shape[1]}x{a.shape[0]}')
HD = (13, 1); BD = (13, 15)
STUBBLE_ALPHA = 120
SKIN = {(255,191,165):2, (255,211,196):2, (255,198,173):2, (252,178,146):1, (253,177,145):1, (249,173,141):1, (244,158,118):1, (239,158,123):0, (218,128,83):0}
HAIR = {(245,128,24):0, (247,140,74):1, (247,148,99):2}
SV = 'Side View'
# ---- head: two faces; the hair comes off into its own piece ----
for nm, label in (('Layer 25', 'Frank'), ('head young', 'Frank lined')):
    a, x, y = layer(SV, nm)
    hm = np.zeros(a.shape[:2], bool)
    for c in HAIR: hm |= rgb(a, c)
    if nm == 'Layer 25':
        hair = a.copy(); hair[~hm] = 0
        put('hair', greys(hair, HAIR), x + HD[0], y + HD[1], 'hair', 'Ginger spikes')
    head = a.copy()
    # under the hair: the scalp. A hair pixel becomes skin where the skull is (it has head on both sides in its row, below the spikes)
    al = a[..., 3] > 0; skin = al & ~hm
    rows = np.nonzero(skin.any(1))[0]; top = rows.min()
    scalp = np.zeros_like(hm)
    for yy in range(a.shape[0]):
        xs = np.nonzero(al[yy])[0]
        if not len(xs): continue
        if yy < top + 1: continue
        scalp[yy, xs.min():xs.max() + 1] |= hm[yy, xs.min():xs.max() + 1]
    # the dome: rows above the first skin row get a rounded cap 1 row up from it
    head[hm & ~scalp] = 0; head[scalp] = (255, 191, 165, 255)
    al2 = head[..., 3] > 0; edge = np.zeros_like(al2)
    for dy, dx in ((0, 1), (0, -1), (1, 0), (-1, 0)):
        sh = np.roll(np.roll(al2, dy, 0), dx, 1)
        if dy == 1: sh[0] = False
        if dy == -1: sh[-1] = False
        if dx == 1: sh[:, 0] = False
        if dx == -1: sh[:, -1] = False
        edge |= al2 & ~sh
    head[scalp & edge] = (239, 158, 123, 255)                            # an outline where the hair was the edge
    put('head' if nm == 'Layer 25' else 'head2', greys(head, SKIN), x + HD[0], y + HD[1], 'head', label)
a, x, y = layer(SV, 'Layer 601', '+Beard')
bd = greys(a, {(154,168,188):1, (192,203,220):2, (90,105,136):0}); bd[..., 3] = np.where(bd[..., 3] > 0, STUBBLE_ALPHA, 0)   # stubble: the skin shows through
put('beard', bd, x + HD[0], y + HD[1], 'beard', 'Frank')
a, x, y = layer(SV, 'Layer 4', 'Nose')
put('nose', greys(a, SKIN), x + HD[0], y + HD[1], 'nose', 'Frank')
a, x, y = layer(SV, 'Layer 615', 'Blemishes')
put('marks', greys(a, {(253,177,145):1}), x + HD[0], y + HD[1], 'feature', 'Frank lines')
for k, nm in enumerate(['Angry', 'Worried', 'Normal', 'Sarcastic']):
    a, x, y = layer(SV, nm, '+Eyebrows')
    put(f'brow{k}', greys(a, {(247,140,74):2}), x + HD[0], y + HD[1], 'brows', 'Frank ' + ['angry', 'worried', 'neutral', 'skeptical'][k], col=k)
# ---- mouths: three sets in the tool's 12 phoneme rows, and 15 one-off mouths; the gold tooth keeps its colour ----
MOUTH = {(39,33,29):0, (34,41,43):0, (239,158,123):1, (244,158,118):1, (246,117,122):(229,56,68)}
ROWS = ['Neutral', 'Ah', 'S', 'Ee', 'F', 'L', 'M', 'Oh', 'R', 'S', 'Uh', 'W-Oo']
for grp, cat in (('normal mouth', 'mouth_fneutral'), ('happy mouth', 'mouth_fhappy'), ('sad mouith', 'mouth_fsad')):
    for i, nm in enumerate(ROWS):
        try: a, x, y = layer(SV, nm, grp)
        except Exception: a, x, y = layer(SV, nm.lower(), grp)
        put(f'{cat}_{i}', greys(a, MOUTH), x + HD[0], y + HD[1], cat, nm, row=i)
ONE = ['Ponder', 'Weird smile', 'Erhhmini', 'W-Oo2', 'Disgusting', 'Sadyell', 'Happyshock', 'Exstatic Shock', 'Erhh', 'Disgust', 'Gormless', 'Painyell', 'Pikashock', 'Scream', 'Gawpmini']
for i, nm in enumerate(ONE):
    a, x, y = layer(SV, nm, 'Mouth_expressions')
    put(f'one_{i}', greys(a, MOUTH), x + HD[0], y + HD[1], 'mouthOneF', nm, row=i)
# ---- body (short) ----
SHIRT = {(199,223,255):2, (173,200,240):1, (156,186,231):0, (246,247,249):(248,248,248), (252,178,146):None, (244,158,118):None, (239,158,123):None, (255,198,173):None, (253,177,145):None, (154,168,188):0}
a, x, y = layer('Body side', 'Layer 12', 'shirt'); put('shirt', greys(a, SHIRT), x + BD[0], y + BD[1], 'top', 'Short sleeve', short=True)
# the front (screen-left) sleeve with its turned-up cuff on top
s, sx, sy = layer('Body side', 'Layer 22', '+toparm_front'); c, cx, cy = layer('Body side', 'Layer 21', '+bottomarm_front')
x0, y0 = min(sx, cx), min(sy, cy); x1 = max(sx + s.shape[1], cx + c.shape[1]); y1 = max(sy + s.shape[0], cy + c.shape[0])
sl = np.zeros((y1 - y0, x1 - x0, 4), np.uint8)
for im, ix, iy in ((s, sx, sy), (c, cx, cy)):
    m = im[..., 3] > 0; sl[iy - y0:iy - y0 + im.shape[0], ix - x0:ix - x0 + im.shape[1]][m] = im[m]
put('usleeve', greys(sl, SHIRT), x0 + BD[0] - 3, y0 + BD[1],   # stored on the template's arm; Frank's own front arm sits 3 in (his preset moves it)
    'usleeve', 'Rolled short', short=True, side='L')
a, x, y = layer('Body side', 'Layer 13', 'neckwear'); put('tie', greys(a, {(29,25,22):2, (39,33,29):1, (46,39,36):(248, 248, 248)}), x + BD[0], y + BD[1], 'neckwear', 'Long tie', short=True)
TROU = {(139,155,180):1, (154,168,188):2, (125,143,170):0, (169,181,198):(248,248,248), (90,105,136):0, (192,203,220):2, (254,231,97):(254,231,97)}
a, x, y = layer('Body side', 'Layer 14', 'Hips'); put('hips', greys(a, TROU), x + BD[0], y + BD[1], 'hips', 'Pinstripe', short=True)
def legs(back, front, grp):
    (b, bx, by), (f, fx, fy) = layer('Body side', back), layer('Body side', front)
    x0, y0 = min(bx, fx), min(by, fy); x1 = max(bx + b.shape[1], fx + f.shape[1]); y1 = max(by + b.shape[0], fy + f.shape[0])
    o = np.zeros((y1 - y0, x1 - x0, 4), np.uint8)
    for im, ix, iy in ((b, bx, by), (f, fx, fy)):
        m = im[..., 3] > 0; o[iy - y0:iy - y0 + im.shape[0], ix - x0:ix - x0 + im.shape[1]][m] = im[m]
    return o, x0, y0
a, x, y = legs('Layer 17', 'Layer 15', '+top leg'); put('thighs', greys(a, TROU), x + BD[0], y + BD[1], 'thighs', 'Pinstripe', short=True)
a, x, y = legs('Layer 18', 'Layer 16', '+bottom leg'); put('calves', greys(a, TROU), x + BD[0], y + BD[1], 'calves', 'Pinstripe', short=True)
a, x, y = layer('Body side', 'Layer 20'); a, x, y = trim(a, x, y)
put('shoe', greys(a, {(63,33,18):1, (51,25,5):0, (119,60,38):2, (27,31,33):(27,31,33), (0,0,0):(27,31,33)}), x + BD[0], y + BD[1], 'shoe', 'Frank brogues', short=True)
json.dump(out, open('frank/pieces.json', 'w'), indent=1)
# ---- eyes: his whites and pupils, and his eyelids as a family in the template's eight lid slots (+ his extra 'Wide+') ----
a, x, y = layer(SV, 'Eye_whites', 'Eyes'); put('whites', greys(a, {(255,255,255):(251,245,244)}), x + HD[0], y + HD[1], 'whites', 'Round')
a, x, y = layer(SV, '+Eye_Pupils', 'Eyes'); put('pupils', a, x + HD[0], y + HD[1], 'pupils', 'Round')
LIDS = [('Normal', 'Open'), ('Areyouserious', 'Sleepy'), ('Squint+', 'Squint'), ('Squint', 'Drowsy'), ('Happyunder', 'Wince'), ('Squint++', 'Narrow'), ('Wide', 'Wide'), ('Blink', 'Closed'), ('Wide+', 'Wide+')]
for i, (nm, label) in enumerate(LIDS):
    a, x, y = layer(SV, nm, 'Expressions'); put(f'lid{i}', greys(a, SKIN), x + HD[0], y + HD[1], 'lidsF', label, row=i)
json.dump(out, open('frank/pieces.json', 'w'), indent=1)
