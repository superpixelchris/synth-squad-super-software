"""The before-and-after picture. Usage:
  python3 ba.py args > a_ba.json          the list of shots (render it with shots.js on both builds, into two folders)
  python3 ba.py make <before dir> <after dir> <out.png>
One row per defect, new body in both columns: "today" (release 5f) | "now" (this branch), enlarged 6x."""
import sys, json
from PIL import Image, ImageDraw
UP = {'armL_u': 150, 'armR_u': -150}; KNEER = {'legR_t': 70, 'legR_c': -80}; BEND = {'armL_u': 80, 'armL_f': 110, 'armR_u': -20, 'armR_f': -135, 'legL_t': 60, 'legL_c': -90, 'legR_t': -25, 'legR_c': 30}
TILT = {'head': 12}; WALK = {'armL_u': 25, 'armR_u': -25, 'legL_t': -25, 'legL_c': 20, 'legR_t': 25, 'legR_c': 10}
S = lambda n: 1000 + n * 7919
ROWS = [  # tag, who, options, view, pose, crop box (figure coordinates), label
 ('cuff', 'Roddy', {}, 'f', None, (18, 56, 62, 80), "Roddy's cuffs: a dot of background between cuff and jacket (FIXED)"),
 ('collar', 'Darrick', {}, 'q', None, (28, 26, 62, 50), "Darrick's collar, 3/4: a 2x2 hole beside the neck (FIXED; also 15 of 100 random looks)"),
 ('hair', 'Sophia', {}, 'f', None, (18, 30, 62, 54), "Sophia's hair at the shoulder: single dots of background (FIXED)"),
 ('slip', S(22), {}, 'q', KNEER, (12, 84, 70, 120), 'Slip-ons, 3/4, knee raised (maxi skirt): the standing shoe hung loose (FIXED)'),
 ('slip2', S(17), {}, 'q', None, (12, 96, 70, 120), 'Slip-ons at rest, 3/4: two rows of ankle were missing (FIXED: the ankle shows)'),
 ('ankle', 'Sophia', {}, 'q', None, (20, 96, 62, 120), "Sophia's heels, 3/4: holes between ankle and shoe (FIXED)"),
 ('denim', S(71), {}, 'q', None, (10, 28, 70, 84), 'A jacket over a tank top lost its sleeves (FIXED) and a tattoo showed on top of sleeves (FIXED)'),
 ('hightop', S(15), {}, 'q', None, (14, 96, 66, 120), "A hightop's collar beside the trouser hem (FIXED)"),
 ('tattoo', S(52), {}, 'q', UP, (-6, 14, 60, 66), 'A tattoo stayed behind when the arm was raised (FIXED: it is on the arm, under the sleeve)'),
 ('knee', 'Roddy', {}, 'b', BEND, (6, 76, 74, 122), 'Bent knee from behind: straight cut edge on the trouser leg (FIXED: round knee)'),
 ('fringe', 'Lauren', {}, 'q', WALK, (14, 92, 70, 122), 'Skin fringe round a turned shoe (FIXED: 2549 faint pixels down to 548 over the cast, 4 views, 5 poses)'),
 ('mug', 'Timi', {'set': {'prop': 'Mug'}}, 'q', None, (40, 68, 66, 92), "A mug's handle keeps its own hole (a hole one piece draws is art and is never filled; the mug's new place is the props fix)"),
 ('shoes', 'Roddy', {}, 'f', None, (26, 94, 54, 110), 'NEW LOOK, please check: the 2-pixel dot of background between the shoes is closed (any shut-in dot at a new-body piece is a seam)'),
 ('jaw', 'Sophia', {}, 'q', None, (32, 30, 56, 48), "NEW LOOK, please check: the 2-pixel dot between Sophia's jaw, hair and neck at 3/4 is closed"),
 ('legs', 'Timi', {}, 'q', None, (20, 84, 62, 120), 'Slit between the legs at 3/4 (NOT CHANGED: needs your decision, see report)'),
 ('shade', 'Timi', {}, 'f', UP, (10, 26, 72, 80), "Shade the arms leave on Timi's waistcoat (NOT CHANGED: needs your decision)"),
 ('tilt', 'Sophia', {}, 'b', TILT, (14, 22, 66, 56), "Notch where the neck meets the collar, head tilted, from behind (NOT CHANGED: same on today's body)"),
 ('scarf', 'Sophia', {'set': {'neckwear': 'Scarf'}}, 'b', None, (14, 22, 66, 56), "Dots in Sophia's hair with a scarf, from behind (NOT CHANGED: same on today's body)"),
]
if sys.argv[1] == 'args':
    print(json.dumps(dict(list=[dict(tag='ba_' + t, who=w, o=dict(rig2=1, **o), view=v, pose=p) for t, w, o, v, p, _, _ in ROWS])))
else:
    A, B, out = sys.argv[2:5]; Z = 6; pad = 10; lab = 22; cells = []
    for t, w, o, v, p, box, label in ROWS:
        x0, y0, x1, y1 = box[0] + 35, box[1] + 12, box[2] + 35, box[3] + 12; pair = []
        for d in (A, B):
            im = Image.open(f'{d}/ba_{t}.png').convert('RGBA').crop((x0, y0, x1, y1)).resize(((x1 - x0) * Z, (y1 - y0) * Z), Image.NEAREST)
            bg = Image.new('RGBA', im.size, (96, 168, 112, 255)); bg.alpha_composite(im); pair.append(bg)
        cells.append((label, pair))
    W = max(p[0].width * 2 + pad * 3 for _, p in cells); W = max(W, 980); H = 40 + sum(p[0].height + lab + pad for _, p in cells)
    S_ = Image.new('RGB', (W, H), (250, 248, 244)); g = ImageDraw.Draw(S_); g.text((pad, 8), 'New body.   Left: today (release 5f)      Right: now (branch fix/small-defects, on the session branch)      6x', fill=(0, 0, 0)); y = 34
    for label, pair in cells:
        g.text((pad, y + 4), label, fill=(20, 20, 20)); y += lab
        g.text((pad, y - 0), '', fill=(0, 0, 0)); S_.paste(pair[0], (pad, y)); S_.paste(pair[1], (pad * 2 + pair[0].width, y)); y += pair[0].height + pad
    S_.save(out)
