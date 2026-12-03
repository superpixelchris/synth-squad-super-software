"""V4 PSB pieces (Roddy, Charles) and Sophia, cut into template sprites (three greys) with the screen position each takes on
the standard (regular) template body. Head pieces: PSB + HD (eyes on the template eyes); body pieces: +13 across and
stretched to the template's neck / shoulder / knee / ground rows (as charles/prep.py)."""
import sys, json, numpy as np
sys.path.insert(0, '/home/claude/rig/chars')
from prep3 import Char, auto, mapped, trim, merge, only, colours, rgb, G
from PIL import Image
LM = [(32, 34), (38, 41), (88, 100), (106, 117)]
def vmap(y):
    for (a, A), (b, B) in zip(LM, LM[1:]):
        if y <= b: return A + (y - a) * (B - A) / (b - a)
    return LM[-1][1] + (y - LM[-1][0])
def stretch(a, y0, y1t=None, top=None):
    h = a.shape[0]; T0 = round(vmap(y0)) if top is None else top
    T1 = round(vmap(y0 + h - 1)) if y1t is None else y1t
    n = T1 - T0 + 1; rows = [min(h - 1, max(0, round((k + 0.5) * h / n - 0.5))) for k in range(n)]
    return a[rows], T0
OUT = {}
def put(key, a, x, y, cat, n, colors=None, **kw):
    a, x, y = trim(a, x, y); f = f'v4/out/{key}.png'; Image.fromarray(a.astype(np.uint8)).save('/home/claude/rig/' + f)
    OUT[key] = dict(cat=cat, n=n, file=f, x=int(x), y=int(y), w=int(a.shape[1]), h=int(a.shape[0]), colors=colors, **kw)
def body(a, x, y): r, T = stretch(a, y); return r, x + 13, T
def fill_rips(g):                                          # rips in the jeans showed the leg drawn underneath: here the jeans are the leg, so a rip is pale threads
    from scipy import ndimage
    al = g[..., 3] > 0; h = ndimage.binary_fill_holes(al) & ~al
    # (gaps between the two legs are open at the bottom, so they're not holes)
    g = g.copy(); g[h] = (248, 248, 248, 255); return g
WG = {(255, 255, 255): 2, (238, 238, 238): 1, (205, 205, 205): 0}           # the V4 pieces' plain greys
WHITE = {'color': '#faf9f4', 'shadeMid': '#c0cbdc', 'shadeDark': '#9aa8bc'}
BELT = [(39, 33, 29)]
BS, SV = 'Body side', 'Side view'
# ================= Roddy =================
R = Char('roddy'); HD = (13, 1)
a, x, y = R.layer(SV, 'roddyoldblemishes', 'blemishes'); put('r_lines', mapped(a, {(252, 178, 146): 1}), x + HD[0], y + HD[1], 'feature', 'Roddy lines')
a, x, y = R.layer(BS, 'suirtjacket', 'jacket'); g, X, Y = body(mapped(a, WG), x, y); put('r_jacket', g, X, Y, 'jacket', 'Roddy suit', WHITE)
a, x, y = R.layer(BS, 'pink shirt', 'shirt'); g, pc = auto(a); g, X, Y = body(g, x, y); put('r_tee', g, X, Y, 'top', 'Roddy tee', pc)
a, x, y = R.layer(BS, 'white shirt', 'shirt'); g, X, Y = body(mapped(a, WG), x, y); put('r_white', g, X, Y, 'top', 'Shed tee', {'color': '#ffffff', 'shadeMid': '#dee1e8', 'shadeDark': '#9aa8bc'})
a, x, y = R.layer(BS, 'TopArm suit', '+toparm_front'); a, x, y = trim(a, x, y); r, T = stretch(a, y, 60, 43); put('r_usleeve', mapped(r, WG), x + 13, T, 'usleeve', 'Roddy suit', WHITE, side='L')
a, x, y = R.layer(BS, 'bottomarmsuit', '+bottomarm_front'); a, x, y = trim(a, x, y); r, T = stretch(a, y, 74, 58); put('r_lsleeve', mapped(r, WG), x + 13, T, 'lsleeve', 'Roddy suit', WHITE, side='L')
a, x, y = R.layer(BS, 'hipssuit', 'Hips'); g, X, Y = body(mapped(a, WG), x, y); put('r_hips', g, X, Y, 'hips', 'Roddy suit', WHITE)
a, x, y = R.layer(BS, 'hipsdenim', 'Hips'); g, JE = auto(a, keep=BELT); g, X, Y = body(g, x, y); put('r_jhips', g, X, Y, 'hips', 'Roddy jeans', JE)
m, mx, my = merge(R.layer(BS, 'toplegsuit', '+leg_back'), R.layer(BS, 'toplegsuit', '+leg_front')); g, X, Y = body(mapped(m, WG), mx, my); put('r_thighs', g, X, Y, 'thighs', 'Roddy suit', WHITE)
m, mx, my = merge(R.layer(BS, 'bottomlegsuit', '+leg_back'), R.layer(BS, 'suitbottomleg', '+leg_front')); g, X, Y = body(mapped(m, WG), mx, my); put('r_calves', g, X, Y, 'calves', 'Roddy suit', WHITE)
DEN = {(90, 157, 198): 2, (74, 134, 180): 2, (65, 119, 160): 1, (51, 93, 125): 0}
m, mx, my = merge(R.layer(BS, 'toplegdenim', '+leg_back'), R.layer(BS, 'toplegdenim', '+leg_front')); g, X, Y = body(mapped(m, DEN), mx, my); g = fill_rips(g); put('r_jthighs', g, X, Y, 'thighs', 'Roddy jeans', JE)
m, mx, my = merge(R.layer(BS, 'bottomlegdenim', '+leg_back'), R.layer(BS, 'bottomlegdenim', '+leg_front')); g, X, Y = body(mapped(m, DEN), mx, my); g = fill_rips(g); put('r_jcalves', g, X, Y, 'calves', 'Roddy jeans', JE)
# ================= Charles =================
C = Char('charles')
a, x, y = C.layer(BS, 'suirtjacket', 'jacket'); g, X, Y = body(mapped(a, WG), x, y); put('c_jacket', g, X, Y, 'jacket', 'Charles suit', WHITE)
a, x, y = C.layer(BS, 'pink shirt', 'shirt'); g, pc = auto(a); g, X, Y = body(g, x, y); put('c_tee', g, X, Y, 'top', 'Charles tee', pc)
a, x, y = C.layer(BS, 'whiteshirt', 'shirt'); g, X, Y = body(mapped(a, WG), x, y); put('c_white', g, X, Y, 'top', 'Charles shirt', {'color': '#ffffff', 'shadeMid': '#dee1e8', 'shadeDark': '#9aa8bc'})
a, x, y = C.layer(BS, 'toparm_whiteshirt', '+toparm_front'); a, x, y = trim(a, x, y); r, T = stretch(a, y); put('c_usleeve', mapped(r, WG), x + 13, T, 'usleeve', 'Charles shirt', None, side='L')
# ================= Sophia (regular height; her eyes sit a row higher than the others', so her face goes +2) =================
S = Char('sophia'); HD = (13, 2); SHINE_ = [(238, 238, 238), (205, 205, 205)]
SK = {(255, 255, 255): 2, (238, 238, 238): 1, (205, 205, 205): 0}
a, x, y = S.layer(SV, 'head thin', '+headshape'); put('s_head', mapped(a, SK), x + HD[0], y + HD[1], 'head', 'Sophia')
a, x, y = S.layer(SV, 'nose 6 - mini', 'Nose'); put('s_nose', mapped(a, SK), x + HD[0], y + HD[1], 'nose', 'Sophia')
HAIR = {(39, 45, 49): 2, (35, 40, 44): 1, (26, 31, 34): 0}
SHINE = {(238, 238, 238): (247, 247, 250), (205, 205, 205): (206, 208, 214)}   # her white streak: always white, whatever colour her hair is
a, x, y = S.layer(SV, 'Layer 2', 'hair'); put('s_hair', mapped(a, {**HAIR, **SHINE}), x + HD[0], y + HD[1], 'hair', 'Sophia long', {'color': '#272d31', 'shadeMid': '#23282c', 'shadeDark': '#1a1f22'})
hb1 = S.layer(SV, 'hair back', '+headshape'); hb2 = S.layer(BS, 'hair back', 'neck')
m, mx, my = merge((hb2[0], hb2[1], hb2[2]), (hb1[0], hb1[1], hb1[2])); put('s_hairback', mapped(m, {**HAIR, **SHINE}), mx + HD[0], my + HD[1], 'hairback', 'Sophia long')
for k, nm in enumerate(['Angry', 'Worried', 'Normal', 'Sarcastic']):
    a, x, y = S.layer(SV, nm, 'thin'); put(f's_brow{k}', mapped(a, {(255, 255, 255): 2}), x + HD[0], y + HD[1], 'brows', 'Sophia ' + ['angry', 'worried', 'neutral', 'skeptical'][k], col=k)
a, x, y = S.layer(BS, 'shirt 4 - tank woman', 'shirt'); g, X, Y = body(mapped(a, WG), x, y)
for yy in range(g.shape[0]):                              # (close the little gaps along its far edge and rounded hem, so nothing shows through)
    xs = np.nonzero(g[yy, :, 3])[0]
    if yy >= g.shape[0] - 6 and len(xs): g[yy, max(1, xs.min() - 3 if yy >= g.shape[0] - 2 else xs.min()):xs.min()][..., :] = g[yy, xs.min()]
    for xx in range(1, g.shape[1] - 1):
        if g[yy, xx, 3] == 0 and g[yy, xx - 1, 3] and g[yy, xx + 1, 3]: g[yy, xx] = g[yy, xx + 1]
put('s_dress', g, X, Y, 'top', 'Busty sweetheart', {'color': '#8b4fb5', 'shadeMid': '#6f3b97', 'shadeDark': '#4f2a70'})
a, x, y = S.layer(BS, 'torso', 'Torso'); g, X, Y = body(mapped(a, SK), x, y); put('s_torso', g, X, Y, 'torso', 'Female torso')   # (her skin torso: the chest shape under low necklines)
a, x, y = S.layer(BS, 'hips 7 - skirt m', 'Hips'); g, X, Y = body(mapped(a, WG), x, y); put('s_skirt', g, X, Y, 'skirt', 'Sophia dress', {'color': '#8b4fb5', 'shadeMid': '#6f3b97', 'shadeDark': '#4f2a70'})
a, x, y = S.layer(BS, 'shoe 3', '+leg_front'); a, x, y = trim(a, x, y); put('s_shoe', mapped(a, {**WG, (115, 115, 115): 0}), x + 13, 117 - a.shape[0] + 1, 'shoe', 'Sophia heels', {'color': '#2a2a2a', 'shadeMid': '#1d1d1d', 'shadeDark': '#101010'})
# her own mouths (the artist's shapes, with her red lipstick): the 12 phoneme rows of each set, and the 15 one-offs
MM = {(39, 33, 29): 0, (34, 41, 43): 0, (26, 31, 34): 0, (111, 61, 37): 1, (239, 158, 123): 1, (253, 177, 145): 1}
ROWS = ['Neutral', 'Ah', 'S', 'Ee', 'F', 'L', 'M', 'Oh', 'R', 'S', 'Uh', 'W-Oo']
for grp, cat in (('normal mouth', 'mouth_sneutral'), ('happy mouth', 'mouth_shappy'), ('sad mouith', 'mouth_ssad')):
    for i, nm in enumerate(ROWS):
        try: a, x, y = S.layer(SV, nm, grp)
        except KeyError: a, x, y = S.layer(SV, nm.lower(), grp)
        put(f's_{cat}_{i}', mapped(a, MM), x + HD[0], y + HD[1], cat, nm, row=i)
ONE = ['Ponder', 'Weird smile', 'Erhhmini', 'W-Oo2', 'Disgusting', 'Sadyell', 'Happyshock', 'Exstatic Shock', 'Erhh', 'Disgust', 'Gormless', 'Painyell', 'Pikashock', 'Scream', 'Gawpmini']
for i, nm in enumerate(ONE):
    a, x, y = S.layer(SV, nm, 'Mouth_expressions'); put(f's_one_{i}', mapped(a, MM), x + HD[0], y + HD[1], 'mouthOneS', nm, row=i)
json.dump(OUT, open('/home/claude/rig/v4/pieces.json', 'w'), indent=1)
for k, v in OUT.items():
    if not v['cat'].startswith('mouth'): print(k, v['cat'], v['n'], v['x'], v['y'], v['w'], v['h'])
