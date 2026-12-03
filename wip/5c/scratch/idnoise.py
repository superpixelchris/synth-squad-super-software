# a picture that differs between two builds is noise if the same build disagrees with itself there: each differing picture is compared across three runs of each build
import sys, json, numpy as np
from PIL import Image
D='/tmp/claude-0/-home-claude/23f4d53e-8966-5e7a-aae1-4b221a3000ba/scratchpad/c5/id/'; A=sys.argv[1].split(','); B=sys.argv[2].split(',')
diff=json.load(open(D+'diff_%s_%s.json'%(A[0],B[0]))); real=[]
L=lambda t,n:np.array(Image.open(D+t+'_'+n).convert('RGBA'))
for n in sorted(diff):
    a=[L(t,n) for t in A]; b=[L(t,n) for t in B]
    same=any((x==y).all() for x in a for y in b); selfa=len({x.tobytes() for x in a}); selfb=len({x.tobytes() for x in b})
    m=np.zeros(a[0].shape[:2],bool)
    for x in a+b: m|=(x!=a[0]).any(2)
    ys=np.where(m.any(1))[0]
    print('%-46s rows %d-%d  %s  (the old build gave %d different pictures in 3 runs, the new %d)'%(n,ys.min()-30,ys.max()-30,'a run of each build agrees: noise' if same else 'NO RUN AGREES',selfa,selfb))
    if not same: real.append(n)
print(len(diff),'pictures differed in the first run;',len(real),'differ in every pairing of runs')
