# CHECK (writes nothing): is every row in the generator really read from the landmark table, at every height?
# The whole figure is moved down K rows: the raw art is shifted as it is loaded, every landmark in the table is K larger, and the short
# height's row map moves with it. If no row number is left written into mann5.py, rig.py, garments.py or wear.py, the whole pack must come
# out as ../body_pack.json with every piece, joint row, landmark and pivot K rows lower and nothing else changed.
#   cd mannequin && python3 checks/dryrun_shift.py [K]
import sys, os, json, numpy as np
HERE=os.path.dirname(os.path.dirname(os.path.abspath(__file__))); sys.path.insert(0,HERE)
K=int(sys.argv[1]) if len(sys.argv)>1 else 3
import landmarks as LMK, mann5 as M
raw0=M.raw
def raw_shifted(body,name):
    a=raw0(body,name); o=np.zeros_like(a); o[K:]=a[:a.shape[0]-K]; assert not a[a.shape[0]-K:].any(); return o
M.raw=raw_shifted
moved=LMK.REGULAR.moved('regular+%d'%K,lambda y:y+K)
for b in LMK.BODIES: LMK.BODIES[b]=moved
for n in list(LMK.DRAWN): LMK.DRAWN[n]=LMK.DRAWN[n].moved(n+'+%d'%K,lambda y:y+K)      # (the children's own tables move too: their bodies are drawn from them)
sh=LMK.HEIGHTS['short']; LMK.HEIGHTS['short']=LMK.Height('short',[c+K for c in sh.cut],sh.head)
import pack
new=pack.build_pack(); ref=json.load(open(os.path.join(HERE,'body_pack.json')))
bad=[]; n=0
for bk in ref:
    for v in ref[bk]:
        a,b=ref[bk][v],new[bk][v]
        for f in ('order','dx','jx','head'):
            if a[f]!=b[f]: bad.append((bk,v,f))
        if [c+K for c in a['cut']]!=b['cut']: bad.append((bk,v,'cut'))
        for f in ('joint','lm'):
            if {k:y+K for k,y in a[f].items()}!=b[f]: bad.append((bk,v,f,b[f]))
        if {k:[x,y+K] for k,(x,y) in a['piv'].items()}!=b['piv']: bad.append((bk,v,'piv'))
        if set(a['parts'])!=set(b['parts']): bad.append((bk,v,'keys',sorted(set(a['parts'])^set(b['parts']))))
        for k,pa in a['parts'].items():
            pb=b['parts'].get(k); n+=1
            if isinstance(pa,str):
                if pa!=pb: bad.append((bk,v,k,'pointer',pa,pb))
            elif pb is None or isinstance(pb,str) or [pa[0],pa[1]+K,pa[2],pa[3]]!=pb:
                bad.append((bk,v,k,'piece',pa[:3],(pb[:3] if isinstance(pb,list) else pb)))
print('figure and table moved down %d rows: %d pieces compared in %d bodies x 4 views'%(K,n,len(ref)))
if bad:
    print(len(bad),'DIFFERENCES (each is a row that did not move with the table):')
    for x in bad[:60]: print('  ',x)
else: print('every piece, joint row, landmark and pivot is the pack\'s, %d rows lower. Nothing else changed.'%K)
