# compose.py DIR A B OUT.png : beard.png from the pictures of tools/shots.js for builds A (before) and B (after), 5x.
import sys, os, numpy as np
from PIL import Image, ImageDraw, ImageFont
D, A, B, OUT = sys.argv[1:5]; S = 5; BG = (205, 205, 212)
F = ImageFont.truetype('/usr/share/fonts/truetype/dejavu/DejaVuSans.ttf', 20); FB = ImageFont.truetype('/usr/share/fonts/truetype/dejavu/DejaVuSans-Bold.ttf', 26)
def tile(tag, name, v, crop):
    im = Image.open(os.path.join(D, '%s_%s_%d.png' % (tag, name, v))).convert('RGBA').crop(crop)
    bg = Image.new('RGBA', im.size, BG + (255,)); bg.alpha_composite(im); return bg.convert('RGB').resize((im.width * S, im.height * S), Image.NEAREST)
def changed(name, v):
    a = np.array(Image.open(os.path.join(D, '%s_%s_%d.png' % (A, name, v))).convert('RGBA')); b = np.array(Image.open(os.path.join(D, '%s_%s_%d.png' % (B, name, v))).convert('RGBA'))
    return int((a != b).any(2).sum())
blocks = []   # each: (title, column labels, rows: (row label, [tiles]))
# Charles
cols = ['front (now)', 'behind: before', 'behind: now', '3/4 behind: before', '3/4 behind: now']; rows = []
for h in ['regular', 'short']:
    for body in ['today', 'new']:
        n = 'charles_%s_%s' % (h, body); cr = (16, 6, 64, 54) if h == 'regular' else (16, 18, 64, 66)
        rows.append(('%s height, %s body' % (h.capitalize(), 'new' if body == 'new' else "today's"), [tile(B, n, 1, cr), tile(A, n, 4, cr), tile(B, n, 4, cr), tile(A, n, 3, cr), tile(B, n, 3, cr)],
                     '%d / %d px changed' % (changed(n, 4), changed(n, 3))))
blocks.append(('Charles (behind and 3/4 behind: before | now)', cols, rows))
# facial hair
FH = sorted({f.split('_')[4] for f in os.listdir(D) if f.startswith(B + '_fh_')}, key=lambda s: (s != 'none', not s.startswith('beard'), s))
for hair in ['bald', 'Tufts', 'Lauren-long', 'Balding']:
    for sz in ['regular', 'short']:
        cr = (24, 10, 56, 48) if sz == 'regular' else (24, 22, 56, 60); rows = []
        for fh in FH:
            n = 'fh_%s_%s_%s' % (hair, sz, fh)
            rows.append((fh.replace('-', ': ').replace('none', 'no facial hair'), [tile(A, n, 4, cr), tile(B, n, 4, cr), tile(A, n, 3, cr), tile(B, n, 3, cr)], '%d / %d px changed' % (changed(n, 4), changed(n, 3))))
        blocks.append(('Head "Aged", hair %s, %s height, new body' % (hair.replace('-', ' '), sz.capitalize()), ['behind: before', 'behind: now', '3/4 behind: before', '3/4 behind: now'], rows))
# layout: facial-hair blocks as columns of rows, two blocks side by side per band
def render(block):
    title, cols, rows = block; tw, th = rows[0][1][0].size; LW = 260; gap = 6
    W = LW + len(cols) * (tw + gap); H = 40 + 30 + len(rows) * (th + gap)
    im = Image.new('RGB', (W, H), (255, 255, 255)); d = ImageDraw.Draw(im); d.text((6, 6), title, fill=(0, 0, 0), font=FB)
    for i, c in enumerate(cols): d.text((LW + i * (tw + gap) + 4, 42), c, fill=(0, 0, 0), font=F)
    for j, (lab, ts, note) in enumerate(rows):
        y = 70 + j * (th + gap); d.text((6, y + th // 2 - 22), lab, fill=(0, 0, 0), font=F); d.text((6, y + th // 2 + 2), note, fill=(90, 90, 90), font=F)
        for i, t in enumerate(ts): im.paste(t, (LW + i * (tw + gap), y))
    return im
ims = [render(b) for b in blocks]; band = [ims[0]]
for i in range(1, len(ims), 2):
    pair = ims[i:i + 2]; w = sum(p.width for p in pair) + 30 * (len(pair) - 1); h = max(p.height for p in pair); c = Image.new('RGB', (w, h), (255, 255, 255)); x = 0
    for p in pair: c.paste(p, (x, 0)); x += p.width + 30
    band.append(c)
W = max(b.width for b in band); H = sum(b.height for b in band) + 30 * len(band); out = Image.new('RGB', (W, H), (255, 255, 255)); y = 0
for b in band: out.paste(b, (0, y)); y += b.height + 30
out.save(OUT, optimize=True); print(OUT, out.size)
