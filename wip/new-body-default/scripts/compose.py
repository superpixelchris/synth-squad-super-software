import sys, numpy as np
from PIL import Image, ImageDraw, ImageFont
a, b, out = sys.argv[1:4]
A = np.array(Image.open(a).convert('RGB')); B = np.array(Image.open(b).convert('RGB'))
bg = A[0, 0]
m = (A != bg).any(2) | (B != bg).any(2); ys, xs = np.nonzero(m)
y0, y1, x0, x1 = max(0, ys.min() - 24), ys.max() + 24, max(0, xs.min() - 24), xs.max() + 24
A, B = A[y0:y1, x0:x1], B[y0:y1, x0:x1]
h, w = A.shape[:2]; gap = 16; top = 56
C = np.zeros((h + top, w * 2 + gap, 3), np.uint8); C[:] = (20, 20, 28)
C[top:, :w] = A; C[top:, w + gap:] = B
im = Image.fromarray(C); d = ImageDraw.Draw(im)
try: f = ImageFont.truetype('/usr/share/fonts/truetype/dejavu/DejaVuSans-Bold.ttf', 30)
except Exception: f = ImageFont.load_default()
d.text((16, 12), '5h default (old body)', fill=(255, 255, 255), font=f)
d.text((w + gap + 16, 12), 'new default (new body)', fill=(255, 255, 255), font=f)
im.save(out); print(im.size)
