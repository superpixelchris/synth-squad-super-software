# Before-and-after sheets from two folders of render.js pictures.
#   python3 wip/teen-props/sheet.py <dir today> <dir now> <out.png> <which> [scale]
# which: main  = the cast on the new body: Regular, Short, Teen x mug, phone, shopping bag x at rest, posed x 3/4, front
#        kids  = Child and Small child on the new body
#        old   = today's body at Short height (unchanged in this branch)
#        hip   = keys on the hip socket and a mug in the left hand
# Every cell is "today | now" side by side, enlarged without smoothing.
import sys
from PIL import Image, ImageDraw, ImageFont
A, B, OUT, WHICH = sys.argv[1:5]; SC = int(sys.argv[5]) if len(sys.argv) > 5 else 6
CROP = (22, 20, 106, 146)                     # the figure with room for a raised arm
BG = (150, 150, 160, 255)
def font(sz):
    for p in ('/usr/share/fonts/truetype/dejavu/DejaVuSans-Bold.ttf', '/usr/share/fonts/truetype/liberation/LiberationSans-Bold.ttf'):
        try: return ImageFont.truetype(p, sz)
        except Exception: pass
    return ImageFont.load_default()
VIEWN = {'q': '3/4', 'f': 'front', 'qb': '3/4 behind', 'b': 'behind'}
PROPN = {'Mug': 'mug', 'Phone': 'phone', 'Shoppingbag': 'shopping bag (long)', 'Keys': 'keys on the hip', 'MugL': 'mug, left hand', 'Briefcase': 'briefcase', 'Book': 'book', 'Coffee': 'coffee'}
SIZEN = {'regular': 'Regular', 'short': 'Short', 'teen': 'Teen', 'child': 'Child', 'small': 'Small child'}
def plan(which):
    if which == 'main': return 'new', [('Charles', 'regular'), ('Frank', 'short'), ('Timi', 'teen')], ['Mug', 'Phone', 'Shoppingbag'], ['rest', 'pose'], ['q', 'f']
    if which == 'kids': return 'new', [('Timi', 'child'), ('Timi', 'small')], ['Mug', 'Phone', 'Shoppingbag'], ['rest', 'pose'], ['q', 'f']
    if which == 'old': return 'old', [('Frank', 'short'), ('Timi', 'teen')], ['Mug', 'Shoppingbag'], ['rest', 'pose'], ['q', 'f']
    if which == 'hip': return 'new', [('Charles', 'regular'), ('Frank', 'short'), ('Timi', 'teen')], ['Keys', 'MugL'], ['rest'], ['q', 'f', 'b']
rig, whos, props, states, views = plan(WHICH)
cw, ch = (CROP[2] - CROP[0]) * SC, (CROP[3] - CROP[1]) * SC
LM, TM, GAP, PG = max(90, 24 * SC), max(40, 12 * SC), SC * 2, SC * 6
rows = [(w, s, st) for (w, s) in whos for st in states]; cols = [(p, v) for p in props for v in views]
W = LM + len(cols) * (2 * cw + GAP) + (len(props) - 1) * PG + GAP; H = TM + len(rows) * (ch + GAP) + GAP
im = Image.new('RGBA', (W, H), (36, 36, 44, 255)); d = ImageDraw.Draw(im); f1, f2 = font(max(12, SC * 4)), font(max(10, SC * 3))
def cell(folder, name):
    c = Image.new('RGBA', (120, 150), BG); c.alpha_composite(Image.open('%s/%s.png' % (folder, name)).convert('RGBA'))
    return c.crop(CROP).resize((cw, ch), Image.NEAREST)
for ci, (p, v) in enumerate(cols):
    x = LM + ci * (2 * cw + GAP) + props.index(p) * PG
    d.text((x + 4, 4), '%s, %s' % (PROPN[p], VIEWN[v]), fill=(255, 255, 255), font=f1)
    d.text((x + 4, TM - f2.size - 6), 'today', fill=(255, 190, 150), font=f2); d.text((x + cw + 4, TM - f2.size - 6), 'if fixed too' if WHICH == 'old' else 'now', fill=(170, 255, 170), font=f2)
    for ri, (w, s, st) in enumerate(rows):
        y = TM + ri * (ch + GAP); n = '_'.join([w, rig, s, p, st, v])
        im.alpha_composite(cell(A, n), (x, y)); im.alpha_composite(cell(B, n), (x + cw, y)); d.line([(x + cw, y), (x + cw, y + ch)], fill=(36, 36, 44), width=1)
for ri, (w, s, st) in enumerate(rows):
    y = TM + ri * (ch + GAP)
    d.text((6, y + 6), SIZEN[s], fill=(255, 255, 255), font=f1); d.text((6, y + 6 + f1.size + 4), w, fill=(200, 200, 210), font=f2)
    d.text((6, y + 6 + f1.size + f2.size + 10), 'at rest' if st == 'rest' else 'posed', fill=(200, 200, 210), font=f2)
    d.text((6, y + 6 + f1.size + 2 * f2.size + 16), "today's body" if rig == 'old' else 'new body', fill=(160, 160, 175), font=f2)
im.convert('RGB').save(OUT); print(OUT, im.size)
