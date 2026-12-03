"""Timi, Lauren and Darrick, cut from their PSBs (40x blocks) into template sprites in greys, with preset colours.
Head pieces: regular, placed so the head sits on the body as drawn (Timi: as Frank, +13/+1; Lauren, Darrick: +13/+3).
Timi is Short: her body pieces are drawn for the short body (+15 down to the knee, 4 shin rows out, the rest +11).
Lauren and Darrick are Tall: body pieces stretched to the template body (shoulders 38->41, knee 85->96, ground 106->117)."""
import pickle, json, numpy as np, sys
from PIL import Image
S = 40; G = (64, 144, 224); HI = (248, 248, 248)
def lum(c): return 0.299 * c[0] + 0.587 * c[1] + 0.114 * c[2]
class Char:
    def __init__(self, name):
        self.name = name; W, H, self.root = pickle.load(open(f'{name}/tree.pkl', 'rb')); self.out = {}; self.colors = {}
    def find(self, node, name):
        for c in node['children']:
            if c.get('name', '').lower() == name.lower(): return c
            if c.get('group'):
                r = self.find(c, name)
                if r: return r
    def layer(self, view, name, inside=None):
        g = self.find(self.root, view)
        if inside: g = self.find(g, inside)
        def walk(n):
            for c in n['children']:
                if c.get('group'):
                    r = walk(c)
                    if r is not None: return r
                elif c['name'].lower() == name.lower() and 'img' in c: return c
        l = walk(g)
        if l is None: raise KeyError(f'{self.name}: {view}/{inside}/{name}')
        a = l['img'][::S, ::S].copy(); t, lf = l['rect'][0] // S, l['rect'][1] // S
        if lf < 0: a = a[:, -lf:]; lf = 0
        if t < 0: a = a[-t:]; t = 0
        return a, lf, t
def rgb(a, c): return (a[..., 0] == c[0]) & (a[..., 1] == c[1]) & (a[..., 2] == c[2]) & (a[..., 3] > 0)
def colours(a): return sorted({tuple(int(v) for v in p[:3]) for p in a[a[..., 3] > 0]}, key=lambda c: -lum(c))
def auto(a, keep=(), drop=(), hi=False):
    """the piece's own colours -> three greys by brightness (largest gaps split them); 'keep' colours stay as drawn.
       Returns the grey sprite and the preset colours {color, shadeMid, shadeDark[, shadeHi]}"""
    cs = [c for c in colours(a) if c not in keep and c not in drop]
    cnt = {c: int(rgb(a, c).sum()) for c in cs}
    o = np.zeros_like(a); lv = {}
    if hi and len(cs) >= 4: lv[cs[0]] = 'hi'; rest = cs[1:]
    else: rest = cs
    n = len(rest)
    if n == 1: groups = [[rest[0]]]
    elif n == 2: groups = [[rest[0]], [rest[1]]]
    else:
        L = [lum(c) for c in rest]; gaps = sorted(range(n - 1), key=lambda i: -(L[i] - L[i + 1]))[:2]; cuts = sorted(gaps)
        groups = [rest[:cuts[0] + 1], rest[cuts[0] + 1:cuts[1] + 1], rest[cuts[1] + 1:]]
    levels = [2, 0] if len(groups) == 2 else [2, 1, 0][:len(groups)]
    rep = {}
    for g_, L_ in zip(groups, levels):
        for c in g_: lv[c] = L_
        rep[L_] = max(g_, key=lambda c: cnt[c])
    for c, L_ in lv.items():
        k = rgb(a, c); o[k, :3] = HI if L_ == 'hi' else G[L_]; o[k, 3] = 255
    for c in keep: k = rgb(a, c); o[k] = a[k]
    hexc = lambda c: '#%02x%02x%02x' % c
    pc = {'color': hexc(rep[2]), 'shadeMid': hexc(rep.get(1, rep[2])), 'shadeDark': hexc(rep.get(0, rep.get(1, rep[2])))}
    if 'hi' in lv.values(): pc['shadeHi'] = hexc(cs[0])
    return o, pc
def mapped(a, m):
    o = np.zeros_like(a)
    for c, L_ in m.items():
        k = rgb(a, c)
        if L_ is None: continue
        o[k, :3] = L_ if isinstance(L_, tuple) else G[L_]; o[k, 3] = 255
    left = (a[..., 3] > 0) & ~np.any([rgb(a, c) for c in m] or [np.zeros(a.shape[:2], bool)], axis=0)
    o[left] = a[left]; return o
def trim(a, x, y):
    ys, xs = np.nonzero(a[..., 3]); return a[ys.min():ys.max() + 1, xs.min():xs.max() + 1], x + int(xs.min()), y + int(ys.min())
def merge(*parts):
    """[(img, x, y), ...] drawn in order -> one image"""
    x0 = min(p[1] for p in parts); y0 = min(p[2] for p in parts); x1 = max(p[1] + p[0].shape[1] for p in parts); y1 = max(p[2] + p[0].shape[0] for p in parts)
    o = np.zeros((y1 - y0, x1 - x0, 4), np.uint8)
    for im, x, y in parts:
        m = im[..., 3] > 0; o[y - y0:y - y0 + im.shape[0], x - x0:x - x0 + im.shape[1]][m] = im[m]
    return o, x0, y0
def only(a, cols):
    k = np.zeros(a.shape[:2], bool)
    for c in cols: k |= rgb(a, c)
    o = a.copy(); o[~k] = 0; return o
def fill(a, base, outline, mine):
    o = a.copy(); sil = a[..., 3] > 0; mm = np.zeros(sil.shape, bool)
    for c in mine: mm |= rgb(a, c)
    o[sil & ~mm] = (*base, 255); edge = np.zeros_like(sil)
    for dy, dx in ((0, 1), (0, -1), (1, 0), (-1, 0)):
        sh = np.roll(np.roll(sil, dy, 0), dx, 1)
        if dy == 1: sh[0] = False
        if dy == -1: sh[-1] = False
        if dx == 1: sh[:, 0] = False
        if dx == -1: sh[:, -1] = False
        edge |= sil & ~sh
    o[edge & ~mm] = (*outline, 255); return o
# ---- placement ----
def tall_rows(a, y):                                # Lauren, Darrick: stretched to the template body
    LM = [(38, 41), (85, 96), (106, 117)]
    def vmap(yy):
        if yy <= LM[0][0]: return yy + (LM[0][1] - LM[0][0])
        for (p, P), (q, Q) in zip(LM, LM[1:]):
            if yy <= q: return P + (yy - p) * (Q - P) / (q - p)
        return yy + (LM[-1][1] - LM[-1][0])
    h = a.shape[0]; T0 = round(vmap(y)); T1 = round(vmap(y + h - 1)); n = T1 - T0 + 1
    rows = [min(h - 1, max(0, round((k + 0.5) * h / n - 0.5))) for k in range(n)]
    return a[rows], T0
def short_rows(a, y):                               # Timi: short body
    CUT = (91, 92, 93, 94)
    keep = [i for i in range(a.shape[0]) if y + i not in CUT]
    first = y + keep[0]; T0 = first + (15 if first <= 90 else 11)
    return a[keep], T0
