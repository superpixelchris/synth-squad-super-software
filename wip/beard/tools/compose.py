# compose.py DIR A B OUT.png LH CS PS R3 R5 : beard.png, main | now, 6x: the fourth review's cases first (R5: dir with nwM/, nwN/ (review4_tools/nw4.js), v4M/, v4N/ (rv4.js),
# smM/, smN/ (tools/small1.js); R3: dir with r3M/, r3N/ (review3_tools/r3.js, main and now) and swM/, swN/
# (review3_tools/sweep.js); CS: dir with main/ and br/ of review2_tools/shots.js; PS: the same for tools/posed.js; LH unused now), then the pictures of tools/shots.js for builds A (main) and B (now) in DIR.
import sys, os, numpy as np
from PIL import Image, ImageDraw, ImageFont
D, A, B, OUT, LH, CS, PS, R3, R5 = sys.argv[1:10]; S = 6; BG = (205, 205, 212)
F = ImageFont.truetype('/usr/share/fonts/truetype/dejavu/DejaVuSans.ttf', 20); FB = ImageFont.truetype('/usr/share/fonts/truetype/dejavu/DejaVuSans-Bold.ttf', 26)
def tile(tag, name, v, crop):
    im = Image.open(os.path.join(D, '%s_%s_%d.png' % (tag, name, v))).convert('RGBA').crop(crop)
    bg = Image.new('RGBA', im.size, BG + (255,)); bg.alpha_composite(im); return bg.convert('RGB').resize((im.width * S, im.height * S), Image.NEAREST)
def changed(name, v):
    a = np.array(Image.open(os.path.join(D, '%s_%s_%d.png' % (A, name, v))).convert('RGBA')); b = np.array(Image.open(os.path.join(D, '%s_%s_%d.png' % (B, name, v))).convert('RGBA'))
    return int((a != b).any(2).sum())
blocks = []   # each: (title, column labels, rows: (row label, [tiles]))
CR = {'regular': (20, 8, 60, 50), 'short': (20, 20, 60, 62), 'teen': (20, 20, 60, 62), 'child': (20, 30, 60, 72), 'small': (20, 48, 60, 90)}
def tile2(path, crop):
    im = Image.open(path).convert('RGBA').crop(crop); bg = Image.new('RGBA', im.size, BG + (255,)); bg.alpha_composite(im); return bg.convert('RGB').resize((im.width * S, im.height * S), Image.NEAREST)
def ch2(a, b):
    return int((np.array(Image.open(a).convert('RGBA')) != np.array(Image.open(b).convert('RGBA'))).any(2).sum())
cols2 = ['behind: main', 'behind: now', '3/4 behind: main', '3/4 behind: now']; rows = []
J = lambda *p: os.path.join(*p)
for dm, dn, f, sz, lab in [(J(R5, 'nwM'), J(R5, 'nwN'), 'nw_Bandana_Bob_Long_short_r1', 'short', 'D1 Bandana + Bob, Long head, Short, new body'),
                           (J(R5, 'nwM'), J(R5, 'nwN'), 'nw_Bandana_Feathered_Oval_teen_r1', 'teen', 'D1 Bandana + Feathered, Oval head, Teen'),
                           (J(R5, 'nwM'), J(R5, 'nwN'), 'nw_Bandana_Asymmetric_Oval_short_r0', 'short', "D1 Bandana + Asymmetric, Oval, Short, today's body"),
                           (J(R5, 'nwM'), J(R5, 'nwN'), 'nw_Bandana_-bald-_Long_short_r1', 'short', 'D1 Bandana, bald, Long head, Short (was an open notch)'),
                           (J(R5, 'v4M'), J(R5, 'v4N'), 'cv_Darrick-swept_Cap-Bandana_Sophia_short_r1_s1_h3', 'short', 'D1 Cap + Bandana, Darrick swept, Short'),
                           (J(R5, 'nwM'), J(R5, 'nwN'), 'nw_Bandana_Bob_Long_regular_r1', 'regular', 'Bandana + Bob at Regular (unchanged since round 4)'),
                           (J(R5, 'smM'), J(R5, 'smN'), 'kn_Bob_Jowly_small_-', 'small', 'Small: the nape side line at row 83 (doubtful, explained)'),
                           (J(CS, 'main'), J(CS, 'br'), 'cast_Charles_regular_new', 'regular', 'Charles preset, Regular, new body'), (J(CS, 'main'), J(CS, 'br'), 'cast_Charles_short_old', 'short', "Charles preset, Short, today's body"),
                           (J(R3, 'r3M'), J(R3, 'r3N'), 'prnd2_06_up', 'child', 'D3 Tied on Aged, Child, arms raised (your call)'), (J(PS, 'main'), J(PS, 'br'), 'ps0_Tied_Aged_regular_b', 'regular', 'Tied on Aged, Regular, head tilted (your call)')]:
    cr = CR[sz]; P = lambda k, v: J(dm if k == 'main' else dn, '%s_%d.png' % (f, v))
    rows.append((lab, [tile2(P('main', 4), cr), tile2(P('br', 4), cr), tile2(P('main', 3), cr), tile2(P('br', 3), cr)], 'now vs main: %d / %d px' % (ch2(P('main', 4), P('br', 4)), ch2(P('main', 3), P('br', 3)))))
blocks.append(('Fourth review: Bandana on Short and Teen (D1), Charles, then the two cases for you (D3, head tilted): main | now', cols2, rows))
cols3 = ['front (now)', 'behind: main', 'behind: now', '3/4 behind: main', '3/4 behind: now']; rows = []
for n, sz, lab in [('col_Ringlets_regular_s0h1', 'regular', 'Ringlets, Regular (darkest skin, dark brown hair)'), ('col_Ringlets_child_s0h1', 'child', 'Ringlets, Child (darkest skin, dark brown hair)'),
                   ('col_Flicked_regular_s0h1', 'regular', 'Flicked, Regular (darkest skin, dark brown hair)'), ('col_Flicked_child_s0h1', 'child', 'Flicked, Child (darkest skin, dark brown hair)'),
                   ('col_Sophia-long_regular_s2h3', 'regular', 'Sophia long, Regular (tan skin, auburn hair)'), ('col_Sophia-long_small_s0h1', 'small', 'Sophia long, Small child (darkest skin, dark brown)'),
                   ('col_Curly_child_s2h3', 'child', 'Curly, Child (tan skin, auburn hair)'),
                   ('rv_rnd3_14', 'small', 'Review look rnd3_14: Small child, Curly'), ('rv_rnd3_27', 'short', 'Review look rnd3_27: Short, Feathered, vest'), ('rv_rnd2_26', 'teen', 'Review look rnd2_26: Teen, Jowly, bandana')]:
    cr = CR[sz]; rows.append((lab, [tile(B, n, 1, cr), tile(A, n, 4, cr), tile(B, n, 4, cr), tile(A, n, 3, cr), tile(B, n, 3, cr)], 'now vs main: %d / %d px' % (changed(n, 4), changed(n, 3))))
blocks.append(('First review: hair sharing a colour with the skin, specks, slit: main | now', cols3, rows))
# Charles
cols = cols3; rows = []
for h in ['regular', 'short']:
    for body in ['today', 'new']:
        n = 'charles_%s_%s' % (h, body); cr = (16, 6, 64, 54) if h == 'regular' else (16, 18, 64, 66)
        rows.append(('%s height, %s body' % (h.capitalize(), 'new' if body == 'new' else "today's"), [tile(B, n, 1, cr), tile(A, n, 4, cr), tile(B, n, 4, cr), tile(A, n, 3, cr), tile(B, n, 3, cr)],
                     '%d / %d px changed' % (changed(n, 4), changed(n, 3))))
blocks.append(('Charles: main | now', cols, rows))
# facial hair
FH = sorted({f.split('_')[4] for f in os.listdir(D) if f.startswith(B + '_fh_')}, key=lambda s: (s != 'none', not s.startswith('beard'), s))
for hair in ['bald', 'Tufts', 'Lauren-long', 'Balding']:
    for sz in ['regular', 'short']:
        cr = (24, 10, 56, 48) if sz == 'regular' else (24, 22, 56, 60); rows = []
        for fh in FH:
            n = 'fh_%s_%s_%s' % (hair, sz, fh)
            rows.append((fh.replace('-', ': ').replace('none', 'no facial hair'), [tile(A, n, 4, cr), tile(B, n, 4, cr), tile(A, n, 3, cr), tile(B, n, 3, cr)], '%d / %d px changed' % (changed(n, 4), changed(n, 3))))
        blocks.append(('Head "Aged", hair %s, %s height, new body' % (hair.replace('-', ' '), sz.capitalize()), ['behind: main', 'behind: now', '3/4 behind: main', '3/4 behind: now'], rows))
# layout: facial-hair blocks as columns of rows, two blocks side by side per band
def render(block):
    title, cols, rows = block; tw, th = rows[0][1][0].size; LW = 470; gap = 6
    W = LW + len(cols) * (tw + gap); H = 40 + 30 + len(rows) * (th + gap)
    im = Image.new('RGB', (W, H), (255, 255, 255)); d = ImageDraw.Draw(im); d.text((6, 6), title, fill=(0, 0, 0), font=FB)
    for i, c in enumerate(cols): d.text((LW + i * (tw + gap) + 4, 42), c, fill=(0, 0, 0), font=F)
    for j, (lab, ts, note) in enumerate(rows):
        y = 70 + j * (th + gap); d.text((6, y + th // 2 - 22), lab, fill=(0, 0, 0), font=F); d.text((6, y + th // 2 + 2), note, fill=(90, 90, 90), font=F)
        for i, t in enumerate(ts): im.paste(t, (LW + i * (tw + gap), y))
    return im
ims = [render(b) for b in blocks]; band = [ims[0], ims[1], ims[2]]
for i in range(3, len(ims), 2):
    pair = ims[i:i + 2]; w = sum(p.width for p in pair) + 30 * (len(pair) - 1); h = max(p.height for p in pair); c = Image.new('RGB', (w, h), (255, 255, 255)); x = 0
    for p in pair: c.paste(p, (x, 0)); x += p.width + 30
    band.append(c)
W = max(b.width for b in band); H = sum(b.height for b in band) + 30 * len(band); out = Image.new('RGB', (W, H), (255, 255, 255)); y = 0
for b in band: out.paste(b, (0, y)); y += b.height + 30
out.save(OUT, optimize=True); print(OUT, out.size)
