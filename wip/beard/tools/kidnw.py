# kidnw.py DIR : pictures of tools/kidnw.js; is each child with neckwear drawn exactly as without it (behind and 3/4 behind; front listed apart)?
import os, sys, numpy as np
from PIL import Image
D = sys.argv[1]; res = {'back_same': 0, 'back_differ': 0, 'front_same': 0, 'front_differ': 0}; dl = []
for f in sorted(os.listdir(D)):
    if not f.endswith('.png') or '_-_' not in f: continue
    a = np.asarray(Image.open(os.path.join(D, f))); v = 'front' if f.endswith('_1.png') else 'back'
    for nw in ['Scarf', 'Bandana', 'Muffler']:
        g = f.replace('_-_', '_' + nw + '_'); b = np.asarray(Image.open(os.path.join(D, g)))
        if (a != b).any(): res[v + '_differ'] += 1; dl.append((g, int((a != b).any(2).sum())))
        else: res[v + '_same'] += 1
print(res); print(dl[:20])
