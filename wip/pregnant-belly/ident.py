# Compares the pictures of two builds made by ident.js:  python3 ident.py dirA dirB
# Everything must be pixel-identical except the pregnant body on the new body (names ..._pregnant_<height>_1_<view>.png).
import sys, os, numpy as np
from PIL import Image
A, B = sys.argv[1:3]; same = diff = 0; bad = []; exp = []
for f in sorted(os.listdir(A)):
    if not f.endswith('.png'): continue
    a = np.array(Image.open(os.path.join(A, f)).convert('RGBA')); b = np.array(Image.open(os.path.join(B, f)).convert('RGBA'))
    n = int((a != b).any(2).sum())
    if not n: same += 1; continue
    p = f.split('_'); (exp if p[0] == 'rnd' and p[2] == 'pregnant' and p[4] == '1' else bad).append((f, n))
print('%d pictures identical; %d differ as meant (pregnant, new body); %d differ that must not' % (same, len(exp), len(bad)))
for f, n in bad: print('  UNEXPECTED', f, n, 'px')
print('pregnant, new body:', ', '.join('%s %d' % (f[4:-4], n) for f, n in exp))
sys.exit(1 if bad else 0)
