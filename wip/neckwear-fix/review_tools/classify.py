# python3 rvt/classify.py : for every image that differed main vs branch, a pixel is a REAL change only if the set of colours it took over all main runs
# (bulk + rechecks) and the set over all branch runs never meet. Everything else is run-to-run noise.
import json, os, glob, collections, numpy as np
from PIL import Image
R = '/tmp/claude-0/-home-user-synth-squad-super-software/eaf9a1d9-0e30-5d59-b999-26ab14ee101d/scratchpad/rv'
L = lambda p: np.asarray(Image.open(p).convert('RGBA')).astype(np.int64)
out = {}
for s in ['cast', 'rand', 'posed', 'castnw', 'nw']:
    d = json.load(open(f'{R}/d_{s}.json')); res = []
    for r in d:
        f = r['f']
        M = [f'{R}/main/{s}/{f}'] + glob.glob(f'{R}/rc/main[123]/{s}/{f}') + ([f'{R}/main2/{s}/{f}'] if os.path.exists(f'{R}/main2/{s}/{f}') else [])
        B = [f'{R}/branch/{s}/{f}'] + glob.glob(f'{R}/rc/branch[123]/{s}/{f}')
        enc = lambda a: ((a[..., 0] * 256 + a[..., 1]) * 256 + a[..., 2]) * 256 + a[..., 3]
        Ms = np.stack([enc(L(p)) for p in M]); Bs = np.stack([enc(L(p)) for p in B])
        real = np.ones(Ms.shape[1:], bool)
        for i in range(len(M)):
            for j in range(len(B)): real &= Ms[i] != Bs[j]
        ys, xs = np.where(real)
        res.append(dict(f=f, runs=[len(M), len(B)], real=int(real.sum()), bbox=[int(xs.min()), int(ys.min()), int(xs.max()), int(ys.max())] if len(xs) else None, holesB=r['holesB']))
    out[s] = res
    rl = [x for x in res if x['real']]
    print(s, 'differ', len(res), 'real', len(rl), 'noise-only', len(res) - len(rl), 'views', collections.Counter(x['f'].split('_v')[-1][0] for x in rl))
json.dump(out, open(f'{R}/classified.json', 'w'), indent=0)
