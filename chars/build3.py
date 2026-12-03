import sys, json, numpy as np
from PIL import Image
sys.path.insert(0, '/home/claude/rig/chars')
from prep3 import *
ALL = {}
def put(ch, key, a, x, y, cat, n, colors=None, **kw):
    a, x, y = trim(a, x, y); f = f'chars/{ch.name}_{key}.png'; Image.fromarray(a.astype(np.uint8)).save(f)
    ALL[f'{ch.name}_{key}'] = dict(cat=cat, n=n, file=f, x=int(x), y=int(y), w=int(a.shape[1]), h=int(a.shape[0]), **kw)
    if colors: ch.colors[key] = colors
def sleeve_style(g):
    """A rolled lower sleeve shaded like the upper sleeve it hangs from: outline, shade beside it on the left, then the
    main colour to the far outline. As cut, it had a dark rim across its top and its shade on the other side, so the lower
    arm read as a separate limb from the elbow down. The cuff (from the first all-dark row) stays as drawn."""
    g = g.copy(); al = g[..., 3] > 0
    for y in range(g.shape[0]):
        xs = np.nonzero(al[y])[0]
        if not len(xs): continue
        if y > 0 and (g[y, xs, 0] == 64).all(): break
        x0, x1 = xs.min(), xs.max()
        for x in range(x0, x1 + 1):
            if not al[y, x]: continue
            v = 64 if x in (x0, x1) else 144 if x == x0 + 1 else 224
            g[y, x, :3] = v
    return g
def body(ch, a, x, y, short):
    r, T = (short_rows if short else tall_rows)(a, y); return r, x + 13, T
def skinmap(base, mid, dark, extra=()):
    m = {base: 2, mid: 1, dark: 0}
    for c in extra: m[c] = min((base, mid, dark), key=lambda b: abs(lum(b) - lum(c))) and m[min((base, mid, dark), key=lambda b: abs(lum(b) - lum(c)))]
    return m
def common_head(ch, HD, skin, brows_names, nose_layer, nose_in='+Nose'):
    SV = 'Side view'
    for k, nm in enumerate(['Angry', 'Worried', 'Normal', 'Sarcastic']):
        a, x, y = ch.layer(SV, nm, '+Eyebrows'); g, pc = auto(a)
        put(ch, f'brow{k}', g, x + HD[0], y + HD[1], 'brows', f'{ch.name.title()} ' + ['angry', 'worried', 'neutral', 'skeptical'][k], pc, col=k)
    a, x, y = ch.layer(SV, nose_layer, nose_in); put(ch, 'nose', mapped(a, skin), x + HD[0], y + HD[1], 'nose', ch.name.title())
# ================= Timi (short) =================
T = Char('timi'); HD = (13, 1); SV = 'Side view'
TS = {(156,87,58): 2, (111,61,37): 1, (93,50,29): 0, (177,97,62): 2, (129,70,44): 1, (87,44,25): 0, (111,59,37): 1, (59,30,17): 0}
a, x, y = T.layer(SV, 'head', '+headshape'); put(T, 'head', mapped(a, TS), x + HD[0], y + HD[1], 'head', 'Timi')
L7, lx, ly = T.layer(SV, 'Layer 7', '+headshape'); hd, hx, hy = T.layer(SV, 'head', '+headshape')
full = lambda im, x0, y0: (lambda o: (o.__setitem__((slice(y0, y0 + im.shape[0]), slice(x0, x0 + im.shape[1])), im), o)[1])(np.zeros((112, 54, 4), np.uint8))
F7, FH = full(L7, lx, ly), full(hd, hx, hy)
diff = (F7[..., 3] > 0) & ~((FH[..., 3] > 0) & (F7[..., :3] == FH[..., :3]).all(-1))
yy, xx = np.mgrid[0:112, 0:54]
hairm = diff & ((yy < 21) | ((xx < 21) & (yy < 33))) & ~((xx < 18) & (yy >= 18) & (yy <= 23))   # the crop and the back, not the ear
hair = F7.copy(); hair[~hairm] = 0; g, pc = auto(hair)
put(T, 'hair', g, HD[0], HD[1], 'hair', 'Timi crop', pc)
fr = F7.copy(); fr[~(diff & rgb(F7, (115,62,57)))] = 0; put(T, 'freckles', mapped(fr, {(115,62,57): 0}), HD[0], HD[1], 'feature', 'Freckles dark')
a, x, y = T.layer(SV, 'Layer 6', '+hat'); g, pc = auto(a); put(T, 'hijab', g, x + HD[0], y + HD[1], 'hat', 'Hijab', pc)
a, x, y = T.layer(SV, 'Layer 8', '+glasses'); g, pc = auto(a); put(T, 'glasses', g, x + HD[0], y + HD[1], 'glasses', 'Timi round', pc)
common_head(T, HD, TS, None, 'Layer 9')
# mouths: the artist's set (Timi, Lauren and Darrick share it) in the 12 phoneme rows, and the 15 one-offs
MM = {(39,33,29): 0, (111,61,37): 1, (239,158,123): 1, (253,177,145): 1}
ROWS = ['Neutral', 'Ah', 'S', 'Ee', 'F', 'L', 'M', 'Oh', 'R', 'S', 'Uh', 'W-Oo']
for grp, cat in (('neutral mouth', 'mouth_mneutral'), ('happy mouth', 'mouth_mhappy'), ('sad mouth', 'mouth_msad')):
    for i, nm in enumerate(ROWS):
        a, x, y = T.layer(SV, nm, grp); put(T, f'{cat}_{i}', mapped(a, MM), x + HD[0], y + HD[1], cat, nm, row=i)
ONE = ['Ponder', 'Weird smile', 'Erhhmini', 'W-Oo2', 'Disgusting', 'Sadyell', 'Happyshock', 'Exstatic Shock', 'Erhh', 'Disgust', 'Gormless', 'Painyell', 'Pikashock', 'Scream', 'Gawpmini']
for i, nm in enumerate(ONE):
    a, x, y = T.layer(SV, nm, 'Mouth_expressions'); put(T, f'one_{i}', mapped(a, MM), x + HD[0], y + HD[1], 'mouthOneM', nm, row=i)
# body
BS = 'Body side'
SH = [(250,249,244), (192,203,220), (154,168,188)]; RED = [(229,56,68), (178,36,51), (72,39,25)]; BADGE = [(254,174,52), (254,231,97)]
a, x, y = T.layer(BS, 'Layer 10', 'shirt')
wc = only(a, RED + BADGE); g, pc = auto(wc, keep=BADGE); g, X, Y = body(T, g, x, y, True); put(T, 'waistcoat', g, X, Y, 'jacket', 'Timi waistcoat', pc, short=True)
sh = fill(only(a, SH + RED + BADGE), (250,249,244), (154,168,188), SH); g, pc = auto(sh); g, X, Y = body(T, g, x, y, True); put(T, 'shirt', g, X, Y, 'top', 'Shed shirt', pc, short=True)
a, x, y = T.layer(BS, 'Lanyard', 'neckwear'); g, X, Y = body(T, a, x, y, True); put(T, 'lanyard', g, X, Y, 'neckwear', 'Lanyard', None, short=True)
a, x, y = T.layer(BS, 'Layer 12', '+toparm_front'); g, pc = auto(a); g, X, Y = body(T, g, x, y, True); put(T, 'usleeve', g, X - 3, Y, 'usleeve', 'Shed shirt', pc, side='L', short=True)
la = T.layer(BS, 'lower arm', '+bottomarm_front'); cf = T.layer(BS, 'rolled up cuff', '+bottomarm_front'); m, mx, my = merge(la, cf)
g, pc = auto(m); g = sleeve_style(g); g, X, Y = body(T, g, mx, my, True); put(T, 'lsleeve', g, X - 3, Y, 'lsleeve', 'Shed rolled', pc, side='L', short=True)
JE = None
a, x, y = T.layer(BS, 'Layer 13', 'Hips'); g, JE = auto(a); g, X, Y = body(T, g, x, y, True); put(T, 'hips', g, X, Y, 'hips', 'Timi jeans', JE, short=True)
m, mx, my = merge(T.layer(BS, 'Layer 16'), T.layer(BS, 'Layer 14')); g, _ = auto(m); g, X, Y = body(T, g, mx, my, True); put(T, 'thighs', g, X, Y, 'thighs', 'Timi jeans', None, short=True)
m, mx, my = merge(T.layer(BS, 'Layer 17'), T.layer(BS, 'Layer 15')); g, _ = auto(m); g, X, Y = body(T, g, mx, my, True); put(T, 'calves', g, X, Y, 'calves', 'Timi jeans', None, short=True)
a, x, y = T.layer(BS, 'Roddy_master_foot_front', '+leg_front'); a, x, y = trim(a, x, y); g, pc = auto(a); put(T, 'shoe', g, x + 13, y + 11, 'shoe', 'Timi sneakers', pc)   # her white sneakers, as drawn
# ================= Lauren (tall) =================
Lr = Char('lauren'); HD = (13, 3)
LS = {(255,211,196): 2, (255,191,165): 1, (249,173,141): 0}
a, x, y = Lr.layer(SV, 'head', '+headshape'); put(Lr, 'head', mapped(a, LS), x + HD[0], y + HD[1], 'head', 'Lauren')
a, x, y = Lr.layer(SV, 'Layer 5', '+hair'); g, pc = auto(a); put(Lr, 'hair', g, x + HD[0], y + HD[1], 'hair', 'Lauren long', pc)
a, x, y = Lr.layer(SV, 'Layer 7', '+headshape'); g, pcb = auto(a); put(Lr, 'hairback', g, x + HD[0], y + HD[1], 'hairback', 'Lauren long', pcb)
common_head(Lr, HD, LS, None, 'Layer 6')
WT = [(255,255,255), (238,238,238), (250,249,244), (154,168,188)]
a8, x8, y8 = Lr.layer(BS, 'Layer 8', 'shirt'); a16, x16, y16 = Lr.layer(BS, 'Layer 16', 'shirt')
tee = only(a8, WT); BL = [(74,134,180), (65,119,160), (51,93,125)]
m, mx, my = merge((tee, x8, y8), (a16, x16, y16))
# the pinafore over the tee: the blue reads as the colour, the white tee keeps its colour
g, pc = auto(m, keep=WT); g, X, Y = body(Lr, g, mx, my, False); put(Lr, 'pinafore', g, X, Y, 'top', 'Pinafore & tee', pc)
a, x, y = Lr.layer(BS, 'Music_Shed_overalls', 'jacket'); g, pcj = auto(a, keep=BADGE); g, X, Y = body(Lr, g, x, y, False); put(Lr, 'overalls', g, X, Y, 'jacket', 'Shed overalls', pcj)
a, x, y = Lr.layer(BS, 'Layer 10', '+Arm_front'); g, pc = auto(a); g, X, Y = body(Lr, g, x, y, False); put(Lr, 'usleeve', g, X - 3, Y, 'usleeve', 'Lauren tee', pc, side='L')
la = Lr.layer(BS, 'lower arm', '+bottomarm_front'); cf = Lr.layer(BS, 'rolled up cuff', '+bottomarm_front'); m, mx, my = merge(la, cf)
g, pc = auto(m); g = sleeve_style(g); g, X, Y = body(Lr, g, mx, my, False); put(Lr, 'lsleeve', g, X - 3, Y, 'lsleeve', 'Lauren rolled', pc, side='L')
m, mx, my = merge(Lr.layer(BS, 'Layer 11', 'Hips'), Lr.layer(BS, 'Layer 13'), Lr.layer(BS, 'Layer 12'))
g, pc = auto(m, keep=[(39,33,29)]); g, X, Y = body(Lr, g, mx, my, False); put(Lr, 'shorts', g, X, Y, 'hips', 'Lauren shorts', pc)
for key, nm in (('thighs', 'topleg'), ('calves', 'bottom leg')):          # her bare legs as drawn (the template's bare legs carry knee seams)
    m, mx, my = merge(Lr.layer(BS, nm, '+leg_back'), Lr.layer(BS, nm, '+leg_front')); g, X, Y = body(Lr, mapped(m, LS), mx, my, False); put(Lr, key, g, X, Y, key, 'Lauren legs')
a, x, y = Lr.layer(BS, 'Layer 14'); a, x, y = trim(a, x, y); g, pc = auto(a, keep=[(246,247,249), (222,225,232)]); put(Lr, 'shoe', g, x + 13, y + 11, 'shoe', 'Lauren flats', pc)
# ================= Darrick (tall) =================
D = Char('darrick'); HD = (13, 3)
DS = {(119,60,38): 2, (98,47,26): 1, (83,40,24): 0, (131,73,44): 2, (91,44,26): 0}
a, x, y = D.layer(SV, 'Layer 25', '+headshape'); put(D, 'head', mapped(a, DS), x + HD[0], y + HD[1], 'head', 'Darrick')
a, x, y = D.layer(SV, 'Layer 9', '+hair'); g, pc = auto(a, hi=True); put(D, 'hair', g, x + HD[0], y + HD[1], 'hair', 'Darrick swept', pc)
common_head(D, HD, DS, None, 'Layer 26')
a, x, y = D.layer(BS, 'Layer 19', 'jacket')
BLK = [(46,39,36), (39,33,29), (29,25,22), (30,26,23), (65,57,53)]; SHW = [(255,255,255), (246,247,249), (192,203,220)]; TIE = [(162,38,51)]
g, pc = auto(only(a, BLK + [(254,231,97), (244,210,62)]), keep=[(254,231,97), (244,210,62)], hi=True); g2, X, Y = body(D, g, x, y, False); put(D, 'jacket', g2, X, Y, 'jacket', 'Darrick suit', pc)
sh = fill(only(a, SHW + TIE), (255,255,255), (192,203,220), SHW); g, pc = auto(sh); g2, X, Y = body(D, g, x, y, False); put(D, 'shirt', g2, X, Y, 'top', 'Darrick shirt', pc)
g, pc = auto(only(a, TIE)); g2, X, Y = body(D, g, x, y, False); put(D, 'tie', g2, X, Y, 'neckwear', 'Darrick tie', {'color': '#a22633', 'shadeMid': '#a22633', 'shadeDark': '#821b26'})
a, x, y = D.layer(BS, 'Layer 21', '+toparm_front'); g, pc = auto(a); g, X, Y = body(D, g, x, y, False); put(D, 'usleeve', g, X - 3, Y, 'usleeve', 'Darrick suit', pc, side='L')
a, x, y = D.layer(BS, 'Layer 22', '+bottomarm_front'); g, pc = auto(a, keep=[(192,203,220), (246,247,249)]); g, X, Y = body(D, g, x, y, False); put(D, 'lsleeve', g, X - 3, Y, 'lsleeve', 'Darrick suit', pc, side='L')
a, x, y = D.layer(BS, 'Layer 18', 'Hips'); g, PT = auto(a); g, X, Y = body(D, g, x, y, False); put(D, 'hips', g, X, Y, 'hips', 'Darrick suit', PT)
m, mx, my = merge(D.layer(BS, 'Layer 13'), D.layer(BS, 'Layer 14')); g, _ = auto(m); g, X, Y = body(D, g, mx, my, False); put(D, 'thighs', g, X, Y, 'thighs', 'Darrick suit')
m, mx, my = merge(D.layer(BS, 'Layer 17'), D.layer(BS, 'Layer 16')); g, _ = auto(m); g, X, Y = body(D, g, mx, my, False); put(D, 'calves', g, X, Y, 'calves', 'Darrick suit')
a, x, y = D.layer(BS, 'Layer 15'); a, x, y = trim(a, x, y); g, pc = auto(a); put(D, 'shoe', g, x + 13, y + 11, 'shoe', 'Darrick heels', pc)
a, x, y = D.layer(BS, 'cape'); a = a[:max(1, 107 - y), :max(1, 54 - x)]; g, pc = auto(a, keep=[(0, 0, 0)]); g2, X, Y = body(D, g, x, y, False); put(D, 'cape', g2, X, Y, 'cape', 'Red cape', pc)   # (as much as the drawing's frame shows)
a, x, y = D.layer(BS, 'cape arms'); g, pc = auto(a); g2, X, Y = body(D, g, x, y, False); put(D, 'mantle', g2, X, Y, 'mantle', 'Fur shoulders', pc)
json.dump(ALL, open('chars/pieces.json', 'w'), indent=1)
json.dump({c.name: c.colors for c in (T, Lr, D)}, open('chars/colors.json', 'w'), indent=1)
print(len(ALL), 'pieces'); [print(k, v['cat'], v['n'], v['x'], v['y'], v['w'], v['h']) for k, v in ALL.items() if not k.split('_', 1)[1].startswith(('mouth', 'one'))]
