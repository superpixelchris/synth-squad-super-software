import sys, json
from PIL import Image, ImageDraw
# usage: sheet.py out.png scale x0 y0 x1 y1 rows.json   rows: [[rowlabel, [[label, path, viewIndexOr-1], ...]], ...]
out, S, x0, y0, x1, y1 = sys.argv[1], int(sys.argv[2]), *map(int, sys.argv[3:7])
rows = json.load(open(sys.argv[7]))
W, H = x1 - x0, y1 - y0
ncol = max(len(r[1]) for r in rows)
LW, TH, PAD = 150, 16, 8
sheet = Image.new('RGB', (LW + ncol * (W * S + PAD) + PAD, len(rows) * (H * S + TH + PAD) + PAD), (27, 27, 47))
d = ImageDraw.Draw(sheet)
for j, (rl, cells) in enumerate(rows):
    Y = PAD + j * (H * S + TH + PAD)
    for k, line in enumerate(rl.split('\n')): d.text((6, Y + TH + 4 + k * 13), line, fill=(255, 255, 255))
    for i, (lab, path, vi) in enumerate(cells):
        X = LW + i * (W * S + PAD)
        im = Image.open(path).convert('RGBA')
        if vi >= 0: im = im.crop((vi * 80, 0, vi * 80 + 80, 128))
        bg = Image.new('RGBA', im.size, (27, 27, 47, 255)); bg.alpha_composite(im)
        c = bg.crop((x0, y0, x1, y1)).resize((W * S, H * S), Image.NEAREST)
        sheet.paste(c.convert('RGB'), (X, Y + TH))
        d.text((X + 2, Y + 2), lab, fill=(255, 231, 97))
sheet.save(out); print(sheet.size)
