#!/usr/bin/env python3
"""Leg close-ups of cast members: python3 legzoom.py DIR_5G DIR_NOW OUT.png [scale] [Name ...]
One row per name and view pair; per view (3/4 front, front, 3/4 behind, behind): original | 5g | now, rows 90-119, enlarged."""
import sys, os
from PIL import Image
REPO = os.path.abspath(os.path.join(os.path.dirname(os.path.abspath(__file__)), '..', '..', '..'))
d0, d1, out = sys.argv[1:4]; S = int(sys.argv[4]) if len(sys.argv) > 4 else 10; names = sys.argv[5:] or ['Sophia', 'Lauren']
X0, X1, Y0, Y1 = 24, 58, 90, 120; w, h = (X1 - X0) * S, (Y1 - Y0) * S; tiles = []
for n in names:
    og = Image.open(os.path.join(REPO, 'cast_originals_2026-11-30', 'pictures', n + '_4views_1x.png')).convert('RGBA')
    for i, k in enumerate(['q', 'f', 'qb', 'b']):
        for t in [og.crop((i * 80, 0, i * 80 + 80, 128)), Image.open(os.path.join(d0, 'cast_%s_n_%s.png' % (n, k))).convert('RGBA'), Image.open(os.path.join(d1, 'cast_%s_n_%s.png' % (n, k))).convert('RGBA')]:
            c = Image.new('RGBA', (80, 128), (255, 255, 255, 255)); c.alpha_composite(t); tiles.append(c.crop((X0, Y0, X1, Y1)).resize((w, h), Image.NEAREST).convert('RGB'))
W = Image.new('RGB', (6 * (w + 6), (len(tiles) // 6) * (h + 6)), (200, 200, 205))
for j, t in enumerate(tiles): W.paste(t, ((j % 6) * (w + 6), (j // 6) * (h + 6)))
W.save(out)
