import sys, json
from PIL import Image, ImageDraw, ImageFont
# sheet.py spec.json out.png : spec = { scale, crop:[x0,y0,x1,y1], cols:[labels], rows:[{label, cells:[path|null,...]}] }
spec = json.load(open(sys.argv[1])); S = spec.get('scale', 6); x0, y0, x1, y1 = spec.get('crop', [0, 0, 80, 128])
cw, ch = (x1 - x0) * S, (y1 - y0) * S; LW = spec.get('labelw', 190); TH = 30; pad = 6
try: F = ImageFont.truetype('/usr/share/fonts/truetype/dejavu/DejaVuSans.ttf', spec.get('font', 15))
except Exception: F = ImageFont.load_default()
cols, rows = spec['cols'], spec['rows']
W = LW + len(cols) * (cw + pad) + pad; H = TH + len(rows) * (ch + pad) + pad
im = Image.new('RGBA', (W, H), (86, 90, 96, 255)); g = ImageDraw.Draw(im)
for i, c in enumerate(cols): g.text((LW + i * (cw + pad) + 4, 6), c, fill=(255, 255, 255, 255), font=F)
for j, r in enumerate(rows):
    y = TH + j * (ch + pad)
    for k, line in enumerate(r['label'].split('\n')): g.text((6, y + 6 + k * 20), line, fill=(255, 255, 255, 255), font=F)
    for i, p in enumerate(r['cells']):
        x = LW + i * (cw + pad); g.rectangle([x, y, x + cw - 1, y + ch - 1], fill=(112, 118, 126, 255))
        if not p: continue
        c = Image.open(p).convert('RGBA')
        if isinstance(r.get('crops'), list) and r['crops'][i]: q = r['crops'][i]; c = c.crop(tuple(q))
        else: c = c.crop((x0, y0, x1, y1))
        c = c.resize((cw, ch), Image.NEAREST); im.paste(c, (x, y), c)
im.save(sys.argv[2]); print(sys.argv[2], im.size)
