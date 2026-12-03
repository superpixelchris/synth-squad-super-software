import os, sys, json, numpy as np
from PIL import Image
from collections import deque
S=sys.argv[1] if len(sys.argv)>1 else '/tmp/claude-0/-home-user-synth-squad-super-software/eaf9a1d9-0e30-5d59-b999-26ab14ee101d/scratchpad/out'
M, B = S+'/main', S+'/br'
def holes(a):
    bg = a[:,:,3] < 128; H, W = bg.shape; out = np.zeros_like(bg); q = deque()
    for y in range(H):
        for x in (0, W-1):
            if bg[y,x] and not out[y,x]: out[y,x]=1; q.append((y,x))
    for x in range(W):
        for y in (0, H-1):
            if bg[y,x] and not out[y,x]: out[y,x]=1; q.append((y,x))
    while q:
        y,x=q.popleft()
        for yy,xx in ((y+1,x),(y-1,x),(y,x+1),(y,x-1)):
            if 0<=yy<H and 0<=xx<W and bg[yy,xx] and not out[yy,xx]: out[yy,xx]=1; q.append((yy,xx))
    return bg & ~out, None
rows = []
files = sorted(f for f in os.listdir(B) if f.endswith('.png'))
for f in files:
    a = np.array(Image.open(M+'/'+f).convert('RGBA')).astype(int); b = np.array(Image.open(B+'/'+f).convert('RGBA')).astype(int)
    d = (a != b).any(2)
    v = f.rsplit('_',1)[1][:-4]
    if not d.any(): rows.append(dict(f=f, v=v, n=0)); continue
    ys, xs = np.nonzero(d)
    ha, _ = holes(a); hb, lab = holes(b)
    newhole = hb & ~ha
    # lost opaque: main opaque, branch transparent; gained: the reverse
    lost = (a[:,:,3] > 127) & (b[:,:,3] <= 127); gain = (a[:,:,3] <= 127) & (b[:,:,3] > 127); recol = d & (a[:,:,3] > 127) & (b[:,:,3] > 127)
    rows.append(dict(f=f, v=v, n=int(d.sum()), r0=int(ys.min()), r1=int(ys.max()), c0=int(xs.min()), c1=int(xs.max()), newhole=int(newhole.sum()),
        lost=int(lost.sum()), gain=int(gain.sum()), recol=int(recol.sum())))
json.dump(rows, open(S+'/cmp.json','w'), indent=0)
import collections
tot = collections.Counter(); dif = collections.Counter()
for r in rows:
    k = r['f'].split('_')[0]; tot[(k, r['v'])] += 1
    if r['n']: dif[(k, r['v'])] += 1
for k in sorted(tot): print(k, tot[k], 'differ', dif[k])
print('front-diff', [r['f'] for r in rows if r['n'] and r['v'] in ('0','1')])
print('newholes', [(r['f'], r['newhole']) for r in rows if r.get('newhole')])
