#!/usr/bin/env python3
"""The before-and-after sheet: python3 sheet.py DIR_5G DIR_NOW OUT.png
6x. Lauren and Sophia in four views, each "original | 5g | now" (new body). Then a bare generated character on the regular, thin, big, short and
child bodies, front and 3/4, each "today's body | 5g | now" (today's body has no bare figure, so it is shown in shorts without shoes; a child has
no today's body). Renders: cast_*.png (wip/cast-5g/tools/cast.js), bare_*.png (bare.js), gen_shorts_*.png (legs.js)."""
import sys, os
from PIL import Image, ImageDraw, ImageFont
REPO = os.path.abspath(os.path.join(os.path.dirname(os.path.abspath(__file__)), '..', '..', '..'))
d0, d1, out = sys.argv[1:4]; S = 6; TW, TH = 80 * S, 128 * S; G, VG, LB = 4, 24, 64
def font(sz):
    for p in ('/usr/share/fonts/truetype/dejavu/DejaVuSans-Bold.ttf', '/usr/share/fonts/truetype/dejavu/DejaVuSans.ttf'):
        if os.path.exists(p): return ImageFont.truetype(p, sz)
    return ImageFont.load_default()
F1, F2 = font(28), font(22)
def tile(im):
    c = Image.new('RGBA', (80, 128), (255, 255, 255, 255))
    if im is not None: c.alpha_composite(im.convert('RGBA'))
    return c.resize((TW, TH), Image.NEAREST).convert('RGB')
def ld(d, n):
    p = os.path.join(d, n); return Image.open(p) if os.path.exists(p) else None
rows = []   # (title, [(group label, [(column label, image)])])
VN = [('q', '3/4 front'), ('f', 'front'), ('qb', '3/4 behind'), ('b', 'behind')]
for n in ['Lauren', 'Sophia']:
    og = Image.open(os.path.join(REPO, 'cast_originals_2026-11-30', 'pictures', n + '_4views_1x.png')).convert('RGBA')
    rows.append((n, [(vn, [('original', og.crop((i * 80, 0, i * 80 + 80, 128))), ('5g', ld(d0, 'cast_%s_n_%s.png' % (n, k))), ('now', ld(d1, 'cast_%s_n_%s.png' % (n, k)))]) for i, (k, vn) in enumerate(VN)]))
gen = [('regular', 'regular', 'Regular'), ('thin', 'regular', 'Thin'), ('big', 'regular', 'Big'), ('regular', 'short', 'Short'), ('regular', 'child', 'Child')]
for a in (gen[:2], gen[2:4], gen[4:]):
    rows.append(('Bare generated character', [('%s, %s' % (nm, vn), [("today's body" if h != 'child' else '(no today\'s body)', ld(d1, 'gen_shorts_%s_%s_o_%s.png' % (b, h, k))), ('5g', ld(d0, 'bare_%s_%s_n_%s.png' % (b, h, k))), ('now', ld(d1, 'bare_%s_%s_n_%s.png' % (b, h, k)))])
                                               for b, h, nm in a for k, vn in (('f', 'front'), ('q', '3/4 front'))]))
GW = 3 * TW + 2 * G; W = 4 * GW + 5 * VG; H = sum(LB + TH + VG for _ in rows) + VG
sheet = Image.new('RGB', (W, H), (200, 200, 205)); dr = ImageDraw.Draw(sheet); y = VG
for title, groups in rows:
    for gi, (gl, cols) in enumerate(groups):
        x = VG + gi * (GW + VG); dr.text((x, y), '%s: %s' % (title, gl), fill=(20, 20, 20), font=F1)
        for ci, (cl, im) in enumerate(cols):
            cx = x + ci * (TW + G); dr.text((cx + 4, y + 36), cl, fill=(60, 60, 60), font=F2); sheet.paste(tile(im), (cx, y + LB))
    y += LB + TH + VG
sheet.save(out); print(out, sheet.size)
