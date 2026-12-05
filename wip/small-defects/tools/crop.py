"""Side-by-side enlarged crops. Usage: python3 crop.py out.png scale x0,y0,x1,y1 a.png b.png ...   (figure coordinates: the harness offset 35,12 is added)"""
import sys
from PIL import Image
out, s, box = sys.argv[1], int(sys.argv[2]), [int(v) for v in sys.argv[3].split(',')]
x0, y0, x1, y1 = box[0] + 35, box[1] + 12, box[2] + 35, box[3] + 12; w, h = x1 - x0, y1 - y0
fs = sys.argv[4:]; W = Image.new('RGBA', (len(fs) * (w * s + 6) + 6, h * s + 12), (255, 0, 255, 255))
for i, f in enumerate(fs):
    im = Image.open(f).convert('RGBA').crop((x0, y0, x1, y1)).resize((w * s, h * s), Image.NEAREST)
    bg = Image.new('RGBA', im.size, (90, 200, 90, 255)); bg.alpha_composite(im); W.paste(bg, (6 + i * (w * s + 6), 6))
W.save(out)
