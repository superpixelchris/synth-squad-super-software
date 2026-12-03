import sys, glob, os, numpy as np
from PIL import Image
# holediff.py DIR A B y0 y1: clear pixels inside the figure (opaque left, right, above, below) in B that are opaque in A
D, a, b = sys.argv[1:4]; y0, y1 = int(sys.argv[4]), int(sys.argv[5]); n = 0
for f in sorted(glob.glob(f'{D}/{a}_*.png')):
    nm = os.path.basename(f)[len(a) + 1:]; A = np.array(Image.open(f).convert('RGBA'))[:, :, 3] > 127; B = np.array(Image.open(f'{D}/{b}_{nm}').convert('RGBA'))[:, :, 3] > 127
    hs = [(x, y) for y in range(y0, y1) for x in range(1, 79) if not B[y, x] and A[y, x] and B[y, :x].any() and B[y, x + 1:].any() and B[:y, x].any() and B[y + 1:, x].any()]
    if hs: print(nm, len(hs), hs[:6]); n += 1
print(n, 'pictures where', b, 'has new clear pixels inside the figure vs', a)
