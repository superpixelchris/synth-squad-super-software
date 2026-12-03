import sys, glob, os, numpy as np
from PIL import Image
# holes.py DIR TAG y0 y1: clear pixels with opaque figure left and right in the same row and above and below in the same column (rows y0..y1), per back/3-4-behind picture
D, TAG = sys.argv[1], sys.argv[2]; y0, y1 = int(sys.argv[3]), int(sys.argv[4]); tot = 0
for f in sorted(glob.glob(f'{D}/{TAG}_*.png')):
    n = os.path.basename(f)[len(TAG) + 1:-4]
    A = np.array(Image.open(f).convert('RGBA'))[:, :, 3] > 127
    hs = []
    for y in range(y0, y1):
        for x in range(1, 79):
            if A[y, x]: continue
            if A[y, :x].any() and A[y, x + 1:].any() and A[:y, x].any() and A[y + 1:, x].any(): hs.append((x, y))
    if hs: print(n, len(hs), hs[:8]); tot += 1
print(tot, 'pictures with holes')
