#!/usr/bin/env python3
"""python3 kid6.py DIR: children: each look with every neckwear against the same look with none (back views): how many differ"""
import sys, os, re, numpy as np
from PIL import Image
from collections import Counter
D = sys.argv[1]; L = lambda p: np.asarray(Image.open(os.path.join(D, p)).convert('RGBA')).astype(int)
tot = dif = 0; by = Counter()
for n in sorted(os.listdir(D)):
    m = re.match(r'kn_(\d+)_(child|small)_(.+)_(\d)\.png$', n)
    if not m or m.group(3) == 'NONE': continue
    ref = 'kn_%s_%s_NONE_%s.png' % (m.group(1), m.group(2), m.group(4)); tot += 1
    if (L(n) != L(ref)).any(): dif += 1; by[m.group(3)] += 1
print(D, 'pairs', tot, 'differ', dif, dict(by))
