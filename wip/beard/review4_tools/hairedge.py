import sys, json, os, numpy as np
from PIL import Image
A,B,J=sys.argv[1:4]
L=lambda p: np.asarray(Image.open(p).convert('RGBA')).astype(int)
out=[]
for r in json.load(open(J)):
    if not r.get('diff') or r['v'] not in (3,4): continue
    a=L(os.path.join(A,r['n'])); b=L(os.path.join(B,r['n'])); op=a[...,3]>127
    top=np.nonzero(op.any(1))[0][0]; hc={tuple(c) for c in a[top:top+5][op[top:top+5]][:,:3]}
    he=[p for p in r.get('light_px',[]) if tuple(b[p[0],p[1],:3]) in hc]
    if he or r.get('holes') or r.get('specks'): out.append((r['n'],r['rows'],'hairedge',he,'holes',r.get('hole_px'),'specks',r.get('speck_px')))
for o in out: print(*o)
print(len(out))
