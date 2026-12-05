import sys, os, numpy as np
from PIL import Image
A, B = sys.argv[1:3]
L = lambda d, f: np.array(Image.open(os.path.join(d, f)).convert('RGBA'))
def diff(fa, fb, da=A, db=B):
    a, b = L(da, fa), L(db, fb); return int((a != b).any(2).sum())
res = {}
names = sorted(f for f in os.listdir(A) if f.endswith('.png'))
for pre_a, pre_b, label in [('o_', 'o_', 'old body 5h vs old body now'), ('n_', 'n_', 'new body 5h vs new body now'), ('d_', 'o_', '5h default vs old body now'), ('n_', 'd_', '5h new body vs default now')]:
    tot = 0; bad = []
    for f in names:
        if not f.startswith(pre_a): continue
        g = pre_b + f[len(pre_a):]
        if not os.path.exists(os.path.join(B, g)): continue
        d = diff(f, g); tot += 1
        if d: bad.append((f[len(pre_a):], d))
    print(f'{label}: {tot} pictures, {len(bad)} differ', bad[:40])
