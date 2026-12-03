# CHECK (writes nothing): the children's bodies (5a).   cd mannequin && python3 checks/kids.py [K]
#  1 every build, size and view builds, and its parts start and end on the rows its table says (landmarks.check, inside rig.parts_rest)
#  2 front and behind are mirror images about the body's centre line
#  3 the parts put back together at rest are the whole drawing
#  4 moved K rows down with its table, every part and pivot comes out K lower and nothing else changes (no row is written outside the table)
#  5 every joint stays closed when it turns: no empty pixel inside the joint's disc at any angle
#  6 only the tones of the shading rules are used
#  7 the shoulder line falls away from the neck in steps of at most two columns a row, and nothing reaches the body's full width on a shelf (5b)
#  8 no stray shade at the ankle and no gap in the shin's shade column (checks/ankle.py, which also covers the adults)
import sys, os, numpy as np
HERE=os.path.dirname(os.path.dirname(os.path.abspath(__file__))); sys.path.insert(0,HERE)
sys.path.insert(0,os.path.join(HERE,'checks'))
import landmarks as LMK, mann5 as M, rig as R, pack as PK
from PIL import Image
K=int(sys.argv[1]) if len(sys.argv)>1 else 3; H,WW,OX=M.H,M.WW,M.OX; bad=[]; n=0
TONES={tuple(M.MAIN),tuple(M.MID),tuple(M.DARK),tuple(M.SOFT)}
for size,lm in LMK.DRAWN.items():
    for body in LMK.KID_BUILDS:
        moved=lm.moved(lm.name+'+%d'%K,lambda y:y+K)
        for view in ('f','q','qb','b'):
            p,order,art,head=PK.view_parts(body,view,size); img,spr=R.whole(p,order,art,head); n+=1
            if view in('f','b'):
                U=np.zeros((H,WW),bool)
                for m in p.values(): U|=m
                for a in art.values(): U|=a[:,:,3]>0
                if not np.array_equal(U,U[:,::-1]): bad.append((size,body,view,'not symmetric'))
            rest=Image.new('RGBA',(WW,H))
            for k in order: rest.alpha_composite(Image.fromarray(spr[k],'RGBA'))
            rest.alpha_composite(Image.fromarray(head,'RGBA'))
            if not np.array_equal(np.array(rest),np.array(img)): bad.append((size,body,view,'parts at rest are not the whole drawing'))
            a=np.array(img); a[head[:,:,3]>0]=0; cols={tuple(c) for c in a[a[:,:,3]>0].tolist()}
            if cols-TONES: bad.append((size,body,view,'tones',cols-TONES))
            if view in('f','b'):                                           # the silhouette's left side from the shoulder line down to the chest: never more than two columns out in one row
                left=[int(np.where(U[y])[0][0]) for y in range(lm.shoulder,lm.chest+3)]; neck=int(np.where(p['neck'][lm.shoulder])[0][0])
                st=[a_-b_ for a_,b_ in zip([neck]+left,left)]
                if max(st)>2 or min(st)<0: bad.append((size,body,view,'shoulder steps',st))
            import ankle; bad+=ankle.specks(body,view,size)
            if view in('f','q'):
                p2,o2,art2,head2,J2=R.parts_rest(body,view,size,moved)
                p1,o1,art1,head1,J1=R.parts_rest(body,view,size)
                JP={l:tuple((x-0.5,y-0.5) for x,y in v) for l,v in J1.items()}   # (rig.rot counts a pixel's centre as its whole number: the pivots, which count its corner, are half a pixel on)
                for k in p1:
                    s=np.zeros_like(p1[k]); s[K:]=p1[k][:-K]
                    if not np.array_equal(s,p2[k]): bad.append((size,body,view,k,'did not move with the table'))
                if {k:(x,y+K) for k,(x,y) in p1.piv.items()}!=dict(p2.piv): bad.append((size,body,view,'pivots did not move'))
                # joints: turn each one through its range and look inside its disc
                Yg,Xg=np.mgrid[0:H,0:WW]
                for limb,(up,low) in R.CH.items():
                    s_=limb[-1]; top,mid=J1[limb]
                    for which,piv,rng in (('top',top,range(-170,171,10)),('mid',mid,range(-150,151,10))):
                        ed=M.edges(p1[low[0]] if which=='mid' else p1[up],int(piv[1])); r=min(piv[0]-ed[0],ed[1]+1-piv[0])-1
                        disc=((Xg+0.5-piv[0])**2+(Yg+0.5-piv[1])**2)<=r*r
                        for deg in rng:
                            ps=R.pose(spr,JP,{limb:(deg,0) if which=='top' else (0,deg)}); cov=np.zeros((H,WW),bool)
                            for k in order: cov|=ps[k][:,:,3]>0
                            if (disc&~cov).any(): bad.append((size,body,view,limb,which,deg,int((disc&~cov).sum()),'open'))
print('%d child bodies built and checked (2 sizes x %d builds x 4 views); table moved %d rows'%(n,len(LMK.KID_BUILDS),K))
if bad:
    print(len(bad),'FAILURES')
    for b in bad[:40]: print('  ',b)
else: print('all pass: tables describe the bodies, front and behind symmetric, parts make the whole, every row follows the table, joints closed at every angle, tones only main/shade/line/inner line, shoulders slope without a shelf, ankles clean')
sys.exit(1 if bad else 0)
