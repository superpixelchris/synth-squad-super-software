# compose7.py R OUT.png TAG : beard.png for round 7, 6x. Rest blocks as round 6 (main | now, now = build TAG); the posed block main | round 6 | now.
# R: the scratch dir holding r6/sM, r6/s<TAG> (tools/sweep6.js), r6/rv5/main, r6/rv5/b<TAG> (review5_tools/rv5.js parts 14-19), r6/q_main, r6/q_b<TAG>
# (tools/q6.json with review5_tools/look5.js), r3M, r3_<TAG> (review3 r3.js), nwM, nw<TAG> (review4 nw4.js), and the posed sets pzM, pz36, pz<TAG>
# ({v4,r3,rv5,ps}: review4 rv4.js parts 30-31, review3 r3.js parts 11-14, review5 rv5.js part 20, tools/posed.js parts 0-1).
import sys, os, numpy as np
from PIL import Image, ImageDraw, ImageFont
R, OUT, T = sys.argv[1:4]; S = 6; BG = (205, 205, 212); J = os.path.join
F = ImageFont.truetype('/usr/share/fonts/truetype/dejavu/DejaVuSans.ttf', 20); FB = ImageFont.truetype('/usr/share/fonts/truetype/dejavu/DejaVuSans-Bold.ttf', 26)
CR = {'regular': (20, 8, 60, 50), 'short': (20, 20, 60, 62), 'teen': (20, 20, 60, 62), 'child': (20, 30, 60, 72), 'small': (20, 48, 60, 90)}
def tile(path, crop):
    im = Image.open(path).convert('RGBA').crop(crop); bg = Image.new('RGBA', im.size, BG + (255,)); bg.alpha_composite(im); return bg.convert('RGB').resize((im.width * S, im.height * S), Image.NEAREST)
def ch(a, b): return int((np.array(Image.open(a).convert('RGBA')) != np.array(Image.open(b).convert('RGBA'))).any(2).sum())
SW = (J(R, 'r6/sM'), J(R, 'r6/s' + T)); RV = (J(R, 'r6/rv5/main'), J(R, 'r6/rv5/b' + T)); Q = (J(R, 'r6/q_main'), J(R, 'r6/q_b' + T))
NW = (J(R, 'nwM'), J(R, 'nw' + T))
pz = lambda s: (J(R, 'pzM', s), J(R, 'pz36', s), J(R, 'pz' + T, s))
blocks = [
 ('D1: the collar line higher than a tee\'s, no neckwear (Short, Teen, Regular)', [
  (SW, 'of_Suit_short_thin_Bob_r1', 'short', 'Suit, Short thin, Bob, new body'), (SW, 'of_Denim_teen_thin_Bob_r0', 'teen', "Denim, Teen, Bob, today's body"),
  (SW, 'of_Zipup_short_thin_Feathered_r1', 'short', 'Zipup, Short thin, Feathered'), (SW, 'of_Frank-suit_short_pregnant_Bob_r0', 'short', 'Frank suit, Short pregnant, Bob'),
  (SW, 'of_Darrick-suit_short_thin_Bob_r1', 'short', 'Darrick suit, Short thin, Bob'), (SW, 'of_Longcoat_short_thin_Bob_r0', 'short', 'Longcoat, Short thin, Bob'),
  (SW, 'of_Shed-overalls_teen_thin_Feathered_r1', 'teen', 'Shed overalls, Teen, Feathered'), (SW, 'of_Busty-crew_short_regular_Bob_r1', 'short', 'Busty crew, Short, Bob'),
  (SW, 'of_Busty-v-neck_teen_thin_Bob_r0', 'teen', 'Busty v-neck, Teen, Bob'), (SW, 'of_Longcoat_regular_regular_Feathered_r1', 'regular', 'Longcoat, Regular, Feathered'),
  (SW, 'of_Darrick-suit_regular_thin_Bob_r1', 'regular', 'Darrick suit, Regular thin, Bob')]),
 ('D2: Sophia long, pregnant, busty scoop / v-neck: now the same with or without neckwear (main grew a row only with neckwear)', [
  (SW, 'd2_Busty-scoop_-_Aged_r0', 'regular', "Busty scoop, no neckwear, Aged, today's body"), (SW, 'd2_Busty-scoop_Bandana_Aged_r0', 'regular', 'Busty scoop + Bandana, Aged'),
  (SW, 'd2_Busty-v-neck_Scarf_Oval_r1', 'regular', 'Busty v-neck + Scarf, Oval, new body')]),
 ('D3: Roddy preset with the Muffler, Regular', [(SW, 'rod_Muffler_regular_r1', 'regular', 'Roddy + Muffler, new body'), (SW, 'rod_Muffler_regular_r0', 'regular', "Roddy + Muffler, today's body")]),
 ('Charles (the beard block)', [(RV, 'cast_Charles_regular_new', 'regular', 'Charles, Regular, new body'), (RV, 'cast_Charles_short_old', 'short', "Charles, Short, today's body"), (RV, 'cast_Charles_teen_new', 'teen', 'Charles, Teen, new body')]),
 ('Changed look, for your eye: neckwear now lies over the nape as drawn', [
  (Q, 'q_band_reg_r1', 'regular', 'Bandana on a tee, Regular: the nape shows beside the band (doubtful: the neck line by the band)'),
  (Q, 'q_band_longcoat_r1', 'regular', 'Bandana with a Longcoat, Regular (doubtful: the band covered the whole nape)'),
  (SW, 'jn_Roddy-suit_Shirt_Bandana_short_thin_r0_Mohican_Square', 'short', 'Bandana, Short: the band\'s bottom row shows beside the knot'),
  (NW, 'nw_Bandana_Bob_Long_short_r1', 'short', 'Bandana + Bob, Short (round-5 D1 case)')]),
 ('Posed (round 7): main | round 6 | now. The nape now stays with the neck when the head turns', [
  (pz('r3'), 'pcast_Charles_new_tiltR', 'regular', 'Charles, head tilted right'), (pz('r3'), 'pcast_Charles_new_tiltL', 'regular', 'Charles, head tilted left'),
  (pz('v4'), 'pcast_Charles_nod', 'regular', 'Charles, nodding'), (pz('r3'), 'pcast_Charles_new_up', 'regular', 'Charles, arms raised'),
  (pz('ps'), 'ps0_Tied_Aged_regular_b', 'regular', 'Tied on Aged, Regular, head tilted'), (pz('ps'), 'ps0_Tied_Sophia_regular_b', 'regular', 'Tied on Sophia, Regular, head tilted'),
  (pz('r3'), 'prnd2_06_tiltL', 'child', 'Random look (Tied on Aged), Child, head tilted left'), (pz('r3'), 'prnd2_06_up', 'child', 'Same look, arms raised'),
  (pz('rv5'), 'p5_08_tilt', 'child', 'Random look, Child, head tilted'), (pz('r3'), 'prnd2_00_tiltL', 'teen', 'Random look, Teen, head tilted left')]),
]
imgs = []
for title, rows in blocks:
    imgs.append(('T', title))
    for dirs, f, sz, lab in rows:
        cr = CR[sz]; P = lambda d, v: J(d, '%s_%d.png' % (f, v))
        if not os.path.exists(P(dirs[-1], 4)): print('missing', f); continue
        names = ['main', 'now'] if len(dirs) == 2 else ['main', 'round 6', 'now']
        cols = ['behind: ' + n for n in names] + ['3/4 behind: ' + n for n in names]
        tiles = [tile(P(d, 4), cr) for d in dirs] + [tile(P(d, 3), cr) for d in dirs]
        imgs.append(('R', lab + '   (now vs main: %d / %d px)' % (ch(P(dirs[0], 4), P(dirs[-1], 4)), ch(P(dirs[0], 3), P(dirs[-1], 3))), tiles, cols))
tw, th = 40 * S, 42 * S; W = 6 * (tw + 12) + 12
H = sum(60 if k[0] == 'T' else th + 70 for k in imgs) + 60
C = Image.new('RGB', (W, H), (255, 255, 255)); g = ImageDraw.Draw(C); y = 10
for k in imgs:
    if k[0] == 'T': g.text((12, y + 14), k[1], fill=(0, 0, 0), font=FB); y += 60; continue
    g.text((12, y), k[1], fill=(30, 30, 30), font=F)
    for i, (c, tl) in enumerate(zip(k[3], k[2])): g.text((12 + i * (tw + 12), y + 24), c, fill=(80, 80, 80), font=F); C.paste(tl.crop((0, 0, tw, th)), (12 + i * (tw + 12), y + 48))
    y += th + 70
C.save(OUT); print(OUT, C.size)
