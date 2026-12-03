import os, sys, json, numpy as np
from PIL import Image
from collections import deque
A, B, OUT = sys.argv[1], sys.argv[2], sys.argv[3]
def outside(al):
    h, w = al.shape; o = np.zeros_like(al, bool); q = deque([(y,x) for x in range(w) for y in (0,h-1)]+[(y,x) for y in range(h) for x in (0,w-1)])
    while q:
        y, x = q.popleft()
        if y < 0 or x < 0 or y >= h or x >= w or o[y, x] or al[y, x]: continue
        o[y, x] = True; q.extend(((y+1, x), (y-1, x), (y, x+1), (y, x-1)))
    return o
tot=0; byv={}; res=[]
for f in sorted(os.listdir(B)):
    if not f.endswith('.png'): continue
    tot+=1
    a=np.asarray(Image.open(A+'/'+f).convert('RGBA')).astype(int); b=np.asarray(Image.open(B+'/'+f).convert('RGBA')).astype(int)
    d=np.any(a!=b,axis=2)
    if not d.any(): continue
    v=f[-5]; byv[v]=byv.get(v,0)+1
    ys,xs=np.nonzero(d)
    newly=int(((a[...,3]>0)&(b[...,3]==0)).sum())
    ea=(a[...,3]==0)&~outside(a[...,3]>0); eb=(b[...,3]==0)&~outside(b[...,3]>0)
    res.append((f,int(ys.min()),int(ys.max()),int(xs.min()),int(xs.max()),int(d.sum()),newly,int((eb&~ea).sum())))
print('total',tot,'differ',len(res),byv)
for r in sorted(res,key=lambda r:(-r[7],-r[6]))[:int(sys.argv[4]) if len(sys.argv)>4 else 30]: print(*r)
json.dump(res,open(OUT,'w'))
