# round2_sheet.py RENDERDIR OUT.png : round 2, before | after at 5x
import sys, os
from PIL import Image, ImageDraw, ImageFont
D, OUT = sys.argv[1], sys.argv[2]; K = 5; BG = (150, 150, 158)
F = lambda n: ImageFont.truetype('/usr/share/fonts/truetype/dejavu/DejaVuSans.ttf', n)
def tile(name, box):
    im = Image.open(os.path.join(D, name + '.png')).convert('RGBA').crop(box); bg = Image.new('RGBA', im.size, BG + (255,)); bg.alpha_composite(im)
    return bg.resize((im.width * K, im.height * K), Image.NEAREST).convert('RGB')
FIG, SHOE = (18, 34, 62, 120), (22, 104, 58, 119)
V = {'q': '3/4 front', 'f': 'front', 'b': 'behind'}
rows = [('Darrick as Child: sleeves were his jacket\'s black, now his shirt\'s white', [('darrick_child_' + v, V[v], FIG) for v in 'qfb']),
        ('Darrick as Small child', [('darrick_small_' + v, V[v], FIG) for v in 'qfb']),
        ('A saved outfit with a dark jacket, worn on a child: sleeves were the jacket\'s, now the top\'s', [('outfit_' + v, V[v], FIG) for v in 'qf']),
        ('Random child looks, the same seed (no beards, grey hair or lipstick now)', [('rnd%d_q' % i, 'look %d' % (i + 1), FIG) for i in range(4)]),
        ('', [('rnd%d_q' % i, 'look %d' % (i + 1), FIG) for i in range(4, 8)]),
        ('The child shoe: outline now as dark as the original shoe drawings\' outline', [('shoe_' + v, V[v], SHOE) for v in 'qf'])]
tw = (FIG[2] - FIG[0]) * K; gap = 30; W = 20 + 4 * (2 * tw + gap)
H = 60 + sum(40 + 26 + (b[3] - b[1]) * K + 20 for _, r in rows for b in [r[0][2]])
sh = Image.new('RGB', (W, H), BG); d = ImageDraw.Draw(sh); d.text((20, 14), 'Round 2: before | after (5x, one square = one pixel)', fill=(0, 0, 0), font=F(28)); y = 60
for title, items in rows:
    d.text((20, y), title, fill=(0, 0, 0), font=F(22)); y += 40
    for i, (n, lbl, box) in enumerate(items):
        x = 20 + i * (2 * tw + gap); d.text((x, y), lbl + ': before | after', fill=(30, 30, 30), font=F(16))
        sh.paste(tile('before_' + n, box), (x, y + 26)); sh.paste(tile('after_' + n, box), (x + tw, y + 26)); d.line([(x + tw, y + 26), (x + tw, y + 26 + (box[3] - box[1]) * K)], fill=(60, 60, 60), width=2)
    y += 26 + (items[0][2][3] - items[0][2][1]) * K + 20
sh.save(OUT); print(OUT, sh.size)
