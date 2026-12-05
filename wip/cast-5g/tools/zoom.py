#!/usr/bin/env python3
"""Inspection crops: python3 zoom.py RENDER_DIR OUT_DIR [S]
Per character and view: original | today's body | new body | difference map (new vs original), cropped to the figure, at S x (default 6).
Difference map: grey = same, magenta = new body draws where the original is clear, cyan = original draws where the new body is clear,
yellow = both draw but the colour differs.  Also used for the defect crops (crop.py)."""
import sys, os, numpy as np
from PIL import Image
HERE = os.path.dirname(os.path.abspath(__file__)); REPO = os.path.abspath(os.path.join(HERE, '..', '..', '..'))
ORIG = os.path.join(REPO, 'cast_originals_2026-11-30', 'pictures')
CAST = ['Frank', 'Roddy', 'Lauren', 'Darrick', 'Sophia', 'Charles', 'Timi']; VIEWS = ['q', 'f', 'qb', 'b']
def load(rd, n, k):
    i = VIEWS.index(k); o = np.asarray(Image.open(os.path.join(ORIG, n + '_4views_1x.png')).convert('RGBA'))[:, i * 80:i * 80 + 80]
    t = np.asarray(Image.open(os.path.join(rd, 'cast_%s_o_%s.png' % (n, k))).convert('RGBA'))
    w = np.asarray(Image.open(os.path.join(rd, 'cast_%s_n_%s.png' % (n, k))).convert('RGBA')); return o, t, w
def dmap(a, b):
    oa, ob = a[..., 3] > 127, b[..., 3] > 127; m = np.zeros(a.shape[:2] + (4,), np.uint8); m[...] = (235, 235, 235, 255)
    m[oa & ob] = (150, 150, 150, 255); m[ob & ~oa] = (255, 0, 255, 255); m[oa & ~ob] = (0, 200, 255, 255)
    m[oa & ob & (a[..., :3] != b[..., :3]).any(2)] = (255, 210, 0, 255); return m
def comp(a, bg=(200, 200, 205)):
    im = Image.new('RGBA', (a.shape[1], a.shape[0]), bg + (255,)); im.alpha_composite(Image.fromarray(np.ascontiguousarray(a))); return im
def strip(panels, box, S, gap=2):
    x0, y0, x1, y1 = box; ims = [comp(p[y0:y1, x0:x1]) for p in panels]; w, h = (x1 - x0) * S, (y1 - y0) * S
    out = Image.new('RGB', (len(ims) * (w + gap * S) - gap * S, h), (255, 255, 255))
    for i, im in enumerate(ims): out.paste(im.resize((w, h), Image.NEAREST).convert('RGB'), (i * (w + gap * S), 0))
    return out
if __name__ == '__main__':
    rd, od = sys.argv[1], sys.argv[2]; S = int(sys.argv[3]) if len(sys.argv) > 3 else 6; os.makedirs(od, exist_ok=True)
    for n in CAST:
        for k in VIEWS:
            o, t, w = load(rd, n, k); strip([o, t, w, dmap(o, w)], (14, 0, 66, 122), S).save(os.path.join(od, 'z_%s_%s.png' % (n, k)))
