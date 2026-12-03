# CHECK (writes nothing): no skin shows through a made top at the shoulder.   cd mannequin && python3 checks/wear_gaps.py [pack.json]
# Every body, view, sleeve (length and fit) and hem is put together at rest in the pack's own layer order, with the crew neck cut. A skin pixel between
# the shoulder line and two rows under the armpit (above the hem's turned corners) that has the top's cloth on both sides of it in its row is a hole:
# any pixel of an arm, and any pixel of the trunk outside the neck opening (one column of rim allowed).
import sys, os, json, numpy as np
HERE=os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
pk=json.load(open(sys.argv[1] if len(sys.argv)>1 else os.path.join(HERE,'body_pack.json'))); bad={}; n=0
def res(V,k):
    p=V['parts'].get(k); return V['parts'][p[1:]] if isinstance(p,str) else p
for bk,B in pk.items():
    for v,V in B.items():
        lm=V['lm']; cut=res(V,'cut:crew')
        for sl in ('short','elbow','34','long','short~baggy','long~baggy'):
            for hem in ('crop','waist','hip','long'):
                own=np.zeros((128,80),np.int8)                          # 0 nothing, 1 trunk skin, 2 cloth, 3 arm or hand skin
                for k in V['order']:
                    if ':' not in k: q=res(V,k); t=3 if k[1:4]=='arm' or k[:4]=='hand' else 1
                    elif k=='top:top': q=res(V,'top:'+hem+':top'); t=2
                    elif k.startswith('top:'): q=res(V,'top:'+sl+'|'+hem+k[3:]); t=2
                    else: continue
                    if q is None: continue
                    for j,r in enumerate(q[3]):
                        for i,ch in enumerate(r):
                            if ch!='0' and not (k=='top:top' and cut and 0<=q[1]+j-cut[1]<len(cut[3]) and 0<=q[0]+i-cut[0]<cut[2] and cut[3][q[1]+j-cut[1]][q[0]+i-cut[0]]!='0'): own[q[1]+j,q[0]+i]=t
                n+=1; hq=res(V,'top:'+hem+':top'); hemrow=hq[1]+len(hq[3])-1
                for y in range(lm['shoulder'],min(lm['armpit']+3,hemrow-1)):
                    xs=np.where(own[y]==2)[0]
                    if not len(xs): continue
                    for x in np.where((own[y]==1)|(own[y]==3))[0]:
                        if xs[0]<x<xs[-1] and (own[y,x]==3 or not (cut[0]-1<=x<cut[0]+cut[2]+1)): bad.setdefault((bk,v,sl),set()).add((int(x),y))
print(n,'dressed figures checked;',len(bad),'with skin showing through the top at the shoulder')
for k,s in sorted(bad.items()): print('  ',k,sorted(s))
sys.exit(1 if bad else 0)
