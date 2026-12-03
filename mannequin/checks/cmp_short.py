# compare the short entries of two packs piece by piece: prints, per kind of piece, how many differ and on which rows  (python3 cmp_short.py old.json new.json [-v key-substring [view]])
import json,sys,re,collections
a=json.load(open(sys.argv[1])); b=json.load(open(sys.argv[2])); vv=sys.argv[4] if len(sys.argv)>4 else None
def res(P,k):
    v=P.get(k); return P[v[1:]] if isinstance(v,str) else v
def grid(p):
    if p is None: return {}
    x0,y0,w,rows=p; return {y0+i:(x0,r) for i,r in enumerate(rows) if r.strip('0')}
tot=collections.OrderedDict()
for bk in a:
    if '|short' not in bk: continue
    for v in a[bk]:
        A,B=a[bk][v]['parts'],b[bk][v]['parts']
        for k in sorted(set(A)|set(B)):
            ga,gb=grid(res(A,k)),grid(res(B,k)); d=sorted(y for y in set(ga)|set(gb) if ga.get(y)!=gb.get(y))
            kind=re.sub(r'\|(reg|slim|wide|a|s)\b','',re.sub(r'[LR](\+|$)',r'\1',k))
            t=tot.setdefault(kind,[0,0,collections.Counter()]); t[0]+=1
            if d:
                t[1]+=1; t[2].update(d)
                if vv and vv in k and bk=='regular|short' and (len(sys.argv)<6 or v==sys.argv[5]):
                    print(bk,v,k)
                    for y in d: print('   %3d old %-40s new %s'%(y,'%d:%s'%ga[y] if y in ga else '-','%d:%s'%gb[y] if y in gb else '-'))
if not vv:
    for k,(n,m,c) in tot.items():
        if m: print('%-34s %3d of %3d differ; rows %s'%(k,m,n,' '.join(map(str,sorted(c)))))
    print('identical kinds:',' '.join(k for k,(n,m,c) in tot.items() if not m))
