import sys, json
from PIL import Image, ImageDraw
# sheet.py spec.json out.png : spec = {"scale":6, "box":[x0,y0,x1,y1], "header":[...col labels], "rows":[["row label", [path, path, ...]] or ["#section title"]]}
S = json.load(open(sys.argv[1])); out = sys.argv[2]
sc = S['scale']; x0, y0, x1, y1 = S['box']; W, H = (x1 - x0) * sc, (y1 - y0) * sc
LW, PAD, TH, SH = 190, 6, 18, 22
nc = len(S['header']); rows = S['rows']
hgt = TH + PAD + sum(SH if r[0].startswith('#') else H + PAD for r in rows) + PAD
sheet = Image.new('RGB', (LW + nc * (W + PAD) + PAD, hgt), (27, 27, 47)); d = ImageDraw.Draw(sheet)
for i, h in enumerate(S['header']): d.text((LW + i * (W + PAD) + 4, 4), h, fill=(255, 231, 97))
Y = TH + PAD
for r in rows:
    if r[0].startswith('#'):
        d.text((6, Y + 5), r[0][1:], fill=(140, 220, 255)); Y += SH; continue
    for k, line in enumerate(r[0].split('\n')): d.text((6, Y + 6 + k * 13), line, fill=(255, 255, 255))
    for i, p in enumerate(r[1]):
        if not p: continue
        im = Image.open(p).convert('RGBA'); bg = Image.new('RGBA', im.size, (27, 27, 47, 255)); bg.alpha_composite(im)
        sheet.paste(bg.crop((x0, y0, x1, y1)).resize((W, H), Image.NEAREST).convert('RGB'), (LW + i * (W + PAD), Y))
    Y += H + PAD
sheet.save(out); print(sheet.size)
