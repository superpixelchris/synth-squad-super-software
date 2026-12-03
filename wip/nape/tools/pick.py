import sys
from PIL import Image
# pick.py OUT scale y0,y1 file1 file2 ...
OUT, sc = sys.argv[1], int(sys.argv[2]); y0, y1 = map(int, sys.argv[3].split(',')); fs = sys.argv[4:]
import os; X0, X1 = map(int, os.environ.get("XR", "0,80").split(",")); W = X1 - X0; H = y1 - y0
sheet = Image.new('RGBA', (len(fs) * (W * sc + 4), H * sc), (200, 200, 200, 255))
for i, f in enumerate(fs):
    im = Image.open(f).convert('RGBA').crop((X0, y0, X1, y1)).resize((W * sc, H * sc), Image.NEAREST)
    sheet.alpha_composite(im, (i * (W * sc + 4), 0))
sheet.save(OUT)
