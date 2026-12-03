# CHECK (writes nothing): no stray shade at the ankle (5b).   cd mannequin && python3 checks/ankle.py
# On every body, height and view, at rest: on each row of the shin from under the knee disc down to the row above the ankle joint, the only
# shade on a leg is the one pixel inside the leg's own right edge (rig.side_shade), and that pixel IS shade or line. Before 5b the round top
# of the foot's ankle disc, narrower than the shin, was shaded as if it were a limb of its own: one stray pixel a row (row 108 on the adults,
# two rows on the children), and a gap in the shade column beside it.
import sys, os, numpy as np
HERE=os.path.dirname(os.path.dirname(os.path.abspath(__file__))); sys.path.insert(0,HERE)
import landmarks as LMK, mann5 as M, rig as R, pack as PK
def specks(body,view,height):
    p,order,art,head=PK.view_parts(body,view,height); img,spr=R.whole(p,order,art,head); a=np.array(img); lm=p.lm; bad=[]
    own=np.full((M.H,M.WW),-1)
    for i,n in enumerate(order): own[p[n]]=i
    mid=(a[:,:,:3]==np.array(M.MID[:3])).all(2)&(a[:,:,3]>0); main=(a[:,:,:3]==np.array(M.MAIN[:3])).all(2)&(a[:,:,3]>0)
    for s in 'LR':
        leg=p['thigh'+s]|p['calf'+s]|p['foot'+s]; vis=np.isin(own,[order.index(k+s) for k in ('thigh','calf','foot')])
        for y in range(lm.knee+5,lm.ankle):
            xs=np.where(leg[y])[0]; xr=xs[-1]; two=xr-xs[0]+1>=10                    # (a leg ten or more wide is shaded two pixels deep)
            for x in np.where(vis[y])[0]:
                if mid[y,x] and x!=xr-1 and not(two and x==xr-2): bad.append((body,height,view,s,int(y),int(x)-M.OX,'stray shade'))
                if x==xr-1 and main[y,x]: bad.append((body,height,view,s,int(y),int(x)-M.OX,'gap in the shade column'))
    return bad
def run():
    bad=[]; n=0
    todo=[(b,h) for b in LMK.BODIES for h in ('regular','short')]+[(b,h) for h in LMK.DRAWN for b in LMK.KID_BUILDS]
    for b,h in todo:
        for v in ('f','q','qb','b'): bad+=specks(b,v,h); n+=1
    return n,bad
if __name__=='__main__':
    n,bad=run(); print('%d figures (every body, height and view): %s'%(n,'no stray shade and no gap in the shade column on any shin' if not bad else '%d FAILURES'%len(bad)))
    for b in bad[:40]: print('  ',b)
    sys.exit(1 if bad else 0)
