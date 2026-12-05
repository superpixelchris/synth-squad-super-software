#!/usr/bin/env python3
"""Metrics: python3 metrics.py RENDER_DIR OUT.json
Per character and view, for today's body (o) and the new body (n) against the original picture:
  sil+  pixels the render draws where the original is clear;  sil-  pixels the original draws that the render leaves clear
  col   pixels both draw but in a different colour
  each split by band: head (above the shoulder row), torso (shoulder..crotch, columns 30-49), arms (arm top..hand end, columns <30 or >49),
  legs (crotch+1 .. ankle-1, outside the arm boxes), feet (ankle row and below).
Rows come from mannequin/landmarks.py (REGULAR, or SHORT for Frank and Timi, who are Short in their presets). Bands are approximate boxes,
not part masks: at 3/4 the turned body shifts a pixel or two across the column split.
"""
import sys, os, json, numpy as np
from PIL import Image
HERE = os.path.dirname(os.path.abspath(__file__)); REPO = os.path.abspath(os.path.join(HERE, '..', '..', '..'))
sys.path.insert(0, os.path.join(REPO, 'mannequin')); import landmarks as L
ORIG = os.path.join(REPO, 'cast_originals_2026-11-30', 'pictures')
CAST = ['Frank', 'Roddy', 'Lauren', 'Darrick', 'Sophia', 'Charles', 'Timi']; VIEWS = ['q', 'f', 'qb', 'b']; SHORT = {'Frank', 'Timi'}
BANDS = ['head', 'torso', 'arms', 'legs', 'feet']
def bands(lm):
    m = {b: np.zeros((128, 80), bool) for b in BANDS}; X = np.arange(80); side = (X < 30) | (X > 49)
    m['head'][:lm.shoulder] = True
    for y in range(lm.shoulder, lm.crotch + 1):
        if lm.arm_top <= y <= lm.hand_end: m['arms'][y, side] = True; m['torso'][y, ~side] = True
        else: m['torso'][y] = True
    for y in range(lm.crotch + 1, lm.ankle):
        if y <= lm.hand_end: m['arms'][y, side] = True; m['legs'][y, ~side] = True
        else: m['legs'][y] = True
    m['feet'][lm.ankle:] = True; return m
def load(p): return np.asarray(Image.open(p).convert('RGBA')).astype(np.int32)
def cmp(o, r, bm):
    so, sr = o[..., 3] > 127, r[..., 3] > 127; add, rem = sr & ~so, so & ~sr; col = so & sr & (o[..., :3] != r[..., :3]).any(2)
    d = {'sil+': int(add.sum()), 'sil-': int(rem.sum()), 'col': int(col.sum()), 'fig': int(so.sum())}
    for b in BANDS: d[b] = [int((add & bm[b]).sum() + (rem & bm[b]).sum()), int((col & bm[b]).sum())]
    return d
def main():
    rd, out = sys.argv[1], sys.argv[2]; res = {}
    for n in CAST:
        lm = L.SHORT if n in SHORT else L.REGULAR; bm = bands(lm)
        og = load(os.path.join(ORIG, n + '_4views_1x.png'))
        for i, k in enumerate(VIEWS):
            o = og[:, i * 80:i * 80 + 80]
            for t in 'on': res['%s_%s_%s' % (n, k, t)] = cmp(o, load(os.path.join(rd, 'cast_%s_%s_%s.png' % (n, t, k))), bm)
    json.dump(res, open(out, 'w'), indent=0)
    VN = {'q': '3/4 front', 'f': 'front', 'qb': '3/4 behind', 'b': 'behind'}
    for n in CAST:
        print('\n### %s\n' % n)
        print('| View | Body | Silhouette (extra / missing) | Colour px | head sil/col | torso sil/col | arms sil/col | legs sil/col | feet sil/col |')
        print('|---|---|---|---|---|---|---|---|---|')
        for k in VIEWS:
            for t, tn in (('o', "today's"), ('n', 'new')):
                d = res['%s_%s_%s' % (n, k, t)]
                print('| %s | %s | %d (%d / %d) | %d | %s |' % (VN[k], tn, d['sil+'] + d['sil-'], d['sil+'], d['sil-'], d['col'],
                      ' | '.join('%d/%d' % tuple(d[b]) for b in BANDS)))
main()
