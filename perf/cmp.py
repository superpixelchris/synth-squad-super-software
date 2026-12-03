import sys, os, numpy as np
from PIL import Image
A, B = sys.argv[1], sys.argv[2]; bad = []; n = 0
for f in sorted(os.listdir(A)):
    if not f.endswith('.png'): continue
    n += 1
    if not os.path.exists(os.path.join(B, f)): bad.append((f, 'missing')); continue
    a = np.array(Image.open(os.path.join(A, f)).convert('RGBA')).astype(int); b = np.array(Image.open(os.path.join(B, f)).convert('RGBA')).astype(int)
    if a.shape != b.shape: bad.append((f, 'size')); continue
    d = (np.abs(a - b).max(-1) > 0).sum()
    if d: bad.append((f, int(d)))
print(f'{n} images, {len(bad)} differ'); [print(' ', x) for x in bad[:40]]
