import os, sys, json, numpy as np
from PIL import Image, ImageDraw
S = os.path.dirname(os.path.abspath(__file__))
DA, DB, DJ = os.environ.get('DA', 'M'), os.environ.get('DB', 'P'), os.environ.get('DJ', 'diff.json')
rows = {r[0]: r for r in json.load(open(S + '/' + DJ))}
files = sys.argv[2:]; out = sys.argv[1]; Z = 8
BG = (120, 200, 230, 255)  # a sky blue: background shows plainly
def crop(path, y0, y1, x0, x1, mark=None):
    im = Image.open(path).convert('RGBA').crop((x0, y0, x1, y1))
    bg = Image.new('RGBA', im.size, BG); bg.alpha_composite(im)
    big = bg.resize((im.width * Z, im.height * Z), Image.NEAREST)
    if mark is not None:
        dr = ImageDraw.Draw(big)
        for (y, x) in mark: dr.rectangle(((x - x0) * Z, (y - y0) * Z, (x - x0 + 1) * Z - 1, (y - y0 + 1) * Z - 1), outline=(255, 0, 255, 255))
    return big
tiles = []
for f in files:
    r = rows[f]; yc = (r[2] + r[3]) // 2
    y0, y1, x0, x1 = max(0, yc - 14), min(128, yc + 12), 18, 62
    a = np.asarray(Image.open(S + '/' + DA + '/' + f).convert('RGBA')).astype(int); b = np.asarray(Image.open(S + '/' + DB + '/' + f).convert('RGBA')).astype(int)
    d = [tuple(p) for p in np.argwhere(np.any(a != b, axis=2))]
    t = [crop(S + '/' + DA + '/' + f, y0, y1, x0, x1), crop(S + '/' + DB + '/' + f, y0, y1, x0, x1), crop(S + '/' + DB + '/' + f, y0, y1, x0, x1, d)]
    W = sum(i.width for i in t) + 2 * 6; H = t[0].height + 22
    row = Image.new('RGBA', (W, H), (255, 255, 255, 255)); dr = ImageDraw.Draw(row)
    dr.text((4, 4), f + '   before | after | after, changed pixels boxed', fill=(0, 0, 0, 255))
    x = 0
    for i in t: row.paste(i, (x, 22)); x += i.width + 6
    tiles.append(row)
W = max(t.width for t in tiles); H = sum(t.height + 8 for t in tiles)
sh = Image.new('RGBA', (W, H), (255, 255, 255, 255)); y = 0
for t in tiles: sh.paste(t, (0, y)); y += t.height + 8
sh.convert('RGB').save(out)
