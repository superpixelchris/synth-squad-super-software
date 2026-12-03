# PROOF for 5b (writes nothing): two packs differ ONLY in the ankle shade pixels.   cd mannequin && python3 checks/cmp_ankle.py old.json [new.json]
# Every field of every body, height and view is compared. Allowed: in a bare foot piece (footL, footR), on the rows of its ankle disc above
# the joint, a pixel that changes between main (1) and shade (2). Anything else (another piece, another row, another tone, a moved or resized
# piece, a pointer, order, dx, jx, cut, head, joint, lm, piv) is reported and fails.
import sys, os, json, collections
HERE=os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
a=json.load(open(sys.argv[1])); b=json.load(open(sys.argv[2] if len(sys.argv)>2 else os.path.join(HERE,'body_pack.json')))
D=lambda x:json.dumps(x,separators=(',',':')); other=[]; px=collections.Counter(); n=0
if set(a)!=set(b): other.append(('bodies',sorted(set(a)^set(b))))
for bk in a:
    for v in a[bk]:
        A,B=a[bk][v],b[bk][v]; ank=A['lm']['ankle']
        for f in set(A)|set(B):
            if f!='parts' and D(A.get(f))!=D(B.get(f)): other.append((bk,v,f))
        if set(A['parts'])!=set(B['parts']): other.append((bk,v,'piece names'))
        for k,pa in A['parts'].items():
            pb=B['parts'].get(k); n+=1
            if pa==pb: continue
            if isinstance(pa,str) or isinstance(pb,str) or pa[:3]!=pb[:3] or len(pa[3])!=len(pb[3]): other.append((bk,v,k,'pointer, place or size')); continue
            for i,(ra,rb) in enumerate(zip(pa[3],pb[3])):
                for j,(ca,cb) in enumerate(zip(ra,rb)):
                    if ca==cb: continue
                    y=pa[1]+i
                    if k in('footL','footR') and ank-4<=y<ank and {ca,cb}=={'1','2'}: px[(bk,k,y,'shade to main' if ca=='2' else 'main to shade')]+=1
                    else: other.append((bk,v,k,y,pa[0]+j,ca+'>'+cb))
print('%d pieces compared in %d bodies x 4 views, every field'%(n,len(a)))
print('%d pixels differ, all in the bare foot pieces on the ankle disc rows above the joint:'%sum(px.values()))
for bk in a:
    r=['%s row %d: %d %s'%(k,y,c,w) for (b_,k,y,w),c in sorted(px.items()) if b_==bk]
    print('  %-15s %s'%(bk,'; '.join(r) if r else 'identical'))
print('anything else:',other if other else 'nothing'); sys.exit(1 if other else 0)
