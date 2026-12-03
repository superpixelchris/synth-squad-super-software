# Children's bodies, stage 5a: the pictures. Reads the mannequin generator and the head, hair and hat layers drawn by the tool's test build
# (heads.js, run with /tmp/claude-0/sp/lg/run.js from inside heads/); writes only here and /home/claude/child_bodies_proposal.png.
import sys, os; sys.dont_write_bytecode=True
sys.path.insert(0,'/home/claude/rig/mannequin')
import numpy as np
from PIL import Image
import mann5 as M, rig as R, pack as PK, landmarks as LMK
H,WW,OX=M.H,M.WW,M.OX; HERE=os.path.dirname(os.path.abspath(__file__))
def layer(look,view,which,drop):
    a=np.array(Image.open(os.path.join(HERE,'heads','%s_%s_%s.png'%(look,view,which))).convert('RGBA')); a[a[:,:,3]<128]=0; a[:,:,3][a[:,:,3]>0]=255
    s=np.zeros((H,WW,4),np.uint8); s[:,OX:OX+80]=a; o=np.zeros_like(s)
    if drop: o[drop:]=s[:-drop]
    else: o=s
    return o
def soften(img,head):
    # the tool's rule for a line inside the figure: the head's skin outline keeps its colour only on the figure's outer edge
    a=np.array(img); U=a[:,:,3]>0; p=np.pad(U,1); edge=U&~(p[:-2,1:-1]&p[2:,1:-1]&p[1:-1,:-2]&p[1:-1,2:])
    k=(head[:,:,3]>0)&(head[:,:,:3]==np.array(M.DARK[:3])).all(2)&~edge; a[k]=M.SOFT; return Image.fromarray(a,'RGBA')
def figure(body,height,view,look='bald',ang=None):
    p,order,art,_=PK.view_parts(body,view,height); lm=p.lm; drop=lm.head_top-LMK.REGULAR.head_top
    head=layer(look,view,'front',drop); back=layer(look,view,'back',drop)
    img,spr=R.whole(p,order,art,head)
    if ang:
        J={l+s:tuple((x-0.5,y-0.5) for x,y in (p.piv[a+s],p.piv[b+s])) for l,a,b in (('arm','shoulder','elbow'),('leg','hip','knee')) for s in 'LR'}
        ps=R.pose(spr,J,ang); img=Image.new('RGBA',(WW,H))
        for n in order: img.alpha_composite(Image.fromarray(ps[n],'RGBA'))
        img.alpha_composite(Image.fromarray(head,'RGBA'))
    else: img=soften(img,head)
    out=Image.fromarray(back,'RGBA'); out.alpha_composite(img); return out,p
if __name__=='__main__':
    # check: the short adult put together this way against the tool's own drawing of it
    for v in ('f','q','qb','b'):
        a=np.array(figure('regular','short',v)[0])[:,OX:OX+80]; t=np.array(Image.open('/home/claude/rig/proposal_small/render/bare_1_short_%s.png'%v).convert('RGBA'))
        d=(a!=t).any(2); rows=sorted(set(np.where(d)[0].tolist())); print(v,int(d.sum()),'rows',rows[:3],'..',rows[-3:], 'above row 60:',int(d[:60].sum()))
    b=np.array(Image.open(os.path.join(HERE,'heads','bald_f_front.png')).convert('RGBA')); print('tool head rows',np.where(b[:,:,3].any(1))[0][[0,-1]], 'skin main',tuple(b[20,40]),M.MAIN)
