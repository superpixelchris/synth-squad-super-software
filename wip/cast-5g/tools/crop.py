#!/usr/bin/env python3
"""Defect crops: python3 crop.py RENDER_DIR OUT_DIR SPEC.json [S]
SPEC: [{"id": "D1", "char": "Darrick", "view": "q", "box": [x0, y0, x1, y1], "title": "...", "today": false}, ...]
Writes OUT_DIR/<id>_<char>_<view>.png: labelled "original | new body" (plus "today's body" in the middle when "today" is true), at S x (default 6)."""
import sys, os, json
from PIL import Image, ImageDraw
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from zoom import load, comp
from sheet import font
def main():
    rd, od, spec = sys.argv[1:4]; S = int(sys.argv[4]) if len(sys.argv) > 4 else 6; os.makedirs(od, exist_ok=True); F = font(18); FT = font(20)
    for c in json.load(open(spec)):
        o, t, w = load(rd, c['char'], c['view']); x0, y0, x1, y1 = c['box']
        panels = [(o, 'original')] + ([(t, "today's body")] if c.get('today') else []) + [(w, 'new body')]
        pw, ph = (x1 - x0) * S, (y1 - y0) * S; gap = 12; top = 64
        im = Image.new('RGB', (len(panels) * (pw + gap) - gap, ph + top), (255, 255, 255)); d = ImageDraw.Draw(im)
        d.text((2, 2), '%s  %s, %s' % (c['id'], c['char'], {'q': '3/4 front', 'f': 'front', 'qb': '3/4 behind', 'b': 'behind'}[c['view']]), fill=(0, 0, 0), font=FT)
        for i, (p, lab) in enumerate(panels):
            x = i * (pw + gap); im.paste(comp(p[y0:y1, x0:x1]).resize((pw, ph), Image.NEAREST).convert('RGB'), (x, top)); d.text((x + 2, 36), lab, fill=(0, 0, 0), font=F)
        im.save(os.path.join(od, '%s_%s_%s.png' % (c['id'], c['char'], c['view'])))
main()
