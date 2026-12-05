#!/usr/bin/env python3
"""Before-and-after sheet: python3 ba.py SPEC.json OUT.png [scale=6]
SPEC: {"cols": ["label", ...], "rows": [{"title": "...", "box": [x0, y0, x1, y1], "imgs": ["a.png", "b.png", ...]}, ...]}
One row per entry, one column per picture, each cropped to the box and enlarged (nearest neighbour) on the tool's grey."""
import sys, json, os
from PIL import Image, ImageDraw, ImageFont
spec = json.load(open(sys.argv[1])); S = int(sys.argv[3]) if len(sys.argv) > 3 else 6
def font(n):
    for p in ('/usr/share/fonts/truetype/dejavu/DejaVuSans-Bold.ttf', '/usr/share/fonts/dejavu/DejaVuSans-Bold.ttf'):
        if os.path.exists(p): return ImageFont.truetype(p, n)
    return ImageFont.load_default()
F, FT = font(15), font(17); gap, top, head = 14, 26, 24; BG = (198, 198, 204)
cols = spec['cols']; rows = spec['rows']
pw = max((r['box'][2] - r['box'][0]) * S for r in rows); W = len(cols) * (pw + gap) + gap
Htot = head + sum(top + (r['box'][3] - r['box'][1]) * S + gap for r in rows)
im = Image.new('RGB', (W, Htot), (255, 255, 255)); d = ImageDraw.Draw(im)
for i, c in enumerate(cols): d.text((gap + i * (pw + gap), 4), c, fill=(0, 0, 0), font=FT)
y = head
for r in rows:
    x0, y0, x1, y1 = r['box']; d.text((gap, y + 4), r['title'], fill=(0, 0, 0), font=F); y += top
    for i, p in enumerate(r['imgs']):
        if not p: continue
        a = Image.open(p).convert('RGBA'); bg = Image.new('RGBA', a.size, BG + (255,)); bg.alpha_composite(a)
        im.paste(bg.crop((x0, y0, x1, y1)).resize(((x1 - x0) * S, (y1 - y0) * S), Image.NEAREST).convert('RGB'), (gap + i * (pw + gap), y))
    y += (y1 - y0) * S + gap
im.save(sys.argv[2]); print(sys.argv[2], im.size)
