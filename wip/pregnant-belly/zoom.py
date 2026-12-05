# A close look at a few tiles: python3 zoom.py out.png Z y0 y1 tile.png tile.png ...   (rows y0..y1 of each tile, side by side)
import sys
from PIL import Image
out, Z, y0, y1 = sys.argv[1], int(sys.argv[2]), int(sys.argv[3]), int(sys.argv[4]); fs = sys.argv[5:]
x0, x1 = 14, 68; w, h = (x1 - x0) * Z, (y1 - y0) * Z
S = Image.new('RGBA', (len(fs) * (w + 6), h), (207, 214, 223, 255))
for i, f in enumerate(fs): S.alpha_composite(Image.open(f).convert('RGBA').crop((x0, y0, x1, y1)).resize((w, h), Image.NEAREST), (i * (w + 6), 0))
S.save(out)
