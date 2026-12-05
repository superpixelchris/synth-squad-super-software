# The mannequin: the bare body in a T-pose, four views, four body types.
# Built from the tool's RAW body art (no taper pass, no tidy/light pass), with the agreed changes, and drawn by ONE renderer:
# outline on the figure's outer edge, a soft line only where one part passes in front of another, one shade rule for the top-left light.
# Rows: every row a body part sits on is named from the body's landmark table (landmarks.py); the raw art is drawn on those rows.
import numpy as np, json, sys, os
from PIL import Image, ImageDraw, ImageFont
import landmarks as LMK
W,H,WW,OX = 80,128,128,24                     # the tool's body frame is 80 wide; the T-pose sheet is 128 wide, the body's x=0 at sheet x=24
MAIN=(255,191,165,255); MID=(252,178,146,255); DARK=(239,158,123,255); SOFT=(242,163,129,255)   # this skin's three tones, and the softened inner line
COL={'o':MAIN,'p':MID,'#':DARK,'q':SOFT,'W':(251,245,244,255),'E':(57,66,96,255),'h':(90,105,136,255),'B':(111,61,37,255),'M':(195,121,89,255)}
HERE=os.path.dirname(os.path.abspath(__file__))
def raw(body,name): return np.array(Image.open(os.path.join(HERE,'raw_%s'%body,name+'.png')).convert('RGBA'))
def m80(a): return a[:,:,3]>127
def is_col(a,c): return (a[:,:,3]>127)&(a[:,:,0]==c[0])&(a[:,:,1]==c[1])&(a[:,:,2]==c[2])
def sheet(mask80,dx=0):
    s=np.zeros((H,WW),bool)
    for x in range(W):
        X=x+OX+dx
        if 0<=X<WW: s[:,X]=mask80[:,x]
    return s
def mir(s): return s[:,::-1].copy()            # about the sheet's middle (63.5) = the body's 39.5
def shift(s,dx):
    o=np.zeros_like(s)
    if dx>0: o[:,dx:]=s[:,:-dx]
    elif dx<0: o[:,:dx]=s[:,-dx:]
    else: o=s.copy()
    return o
def edges(m,y):
    xs=np.where(m[y])[0]
    return (int(xs[0]),int(xs[-1])) if len(xs) else None
def cut_cols(m,cols,side):
    # whole columns taken out: what lies beyond them (on 'side') moves in. Never a squash.
    o=np.zeros_like(m); keep=[x for x in range(m.shape[1]) if x not in cols]
    if side=='R': o[:,:len(keep)]=m[:,keep]
    else: o[:,m.shape[1]-len(keep):]=m[:,keep]
    return o
def inset(m,rows,left=0,right=0):
    o=m.copy()
    for y in rows:
        e=edges(o,y)
        if not e: continue
        if left: o[y,e[0]:e[0]+left]=False
        if right: o[y,e[1]-right+1:e[1]+1]=False
    return o
def smooth(m,y0,y1):
    # a single row that sticks out or in by one pixel between two rows that agree: straightened
    o=m.copy()
    for side in (0,1):
        for y in range(y0+1,y1):
            a,b,c=edges(o,y-1),edges(o,y),edges(o,y+1)
            if not(a and b and c): continue
            if a[side]==c[side] and abs(b[side]-a[side])==1:
                if side==0:
                    if b[0]<a[0]: o[y,b[0]:a[0]]=False
                    else: o[y,a[0]:b[0]]=True
                else:
                    if b[1]>a[1]: o[y,a[1]+1:b[1]+1]=False
                    else: o[y,b[1]+1:a[1]+1]=True
    return o
MITT={-4:(3,7),-3:(1,8),-2:(0,8),-1:(0,8),0:(0,8),1:(0,8),2:(0,8),3:(1,8),4:(3,7)}     # a plain hand: 9 long, 9 tall, no fingers
def tarm(arm80,px,py):
    # py: the row of the shoulder joint
    # the hanging left arm turned a quarter turn about its shoulder to point left (pixels move, none tilt), and the hand on its end
    s=np.zeros((H,WW),bool); ys,xs=np.where(arm80)
    for x,y in zip(xs,ys):
        X=px-(y-py)+OX; Y=py+(x-px)
        if 0<=X<WW and 0<=Y<H: s[Y,X]=True
    xend=px-(int(ys.max())-py)+OX
    for dy,(u,v) in MITT.items(): s[py+dy,xend-8+u:xend-8+v+1]=True
    return s
def bridge(union,x_from,x_to,ymax):
    # the top of the shoulder between the arm and the neck never dips: the hollow is filled (the deltoid). ymax: a row safely below the level arm
    add=np.zeros_like(union); step=1 if x_to>x_from else -1; prev=None
    for X in range(x_from,x_to+step,step):
        col=np.where(union[:ymax,X])[0]
        if not len(col): continue
        t=int(col[0])
        if prev is not None and t>prev: add[prev:t,X]=True; t=prev
        prev=t
    return add
def foot_front(xi,floor):     # toe-on, from the ankle's inner edge outward: five rows, the last on the ground line
    s=np.zeros((H,W),bool)
    for dy,(a,b) in {-4:(xi-7,xi),-3:(xi-8,xi),-2:(xi-9,xi),-1:(xi-9,xi),0:(xi-8,xi-1)}.items(): s[floor+dy,a:b+1]=True
    return s
def foot_side(xa,floor):      # side-on, pointing right, from the back of the ankle
    s=np.zeros((H,W),bool)
    for dy,(a,b) in {-4:(xa,xa+7),-3:(xa-1,xa+9),-2:(xa-1,xa+11),-1:(xa-1,xa+11),0:(xa-1,xa+11)}.items(): s[floor+dy,a:b+1]=True
    return s
def neckmask(a,b,lm):
    # from under the head to three rows into the shoulders, the last row narrower
    s=np.zeros((H,W),bool); s[lm.neck_top:lm.shoulder+3,a:b+1]=True; s[lm.shoulder+3,a+2:b-1]=True; return s
def art(rows,x0,y0):
    # a head written out pixel by pixel, its first row on y0; returns its colours and its shape on the sheet
    img=np.zeros((H,WW,4),np.uint8)
    for j,r in enumerate(rows):
        for i,ch in enumerate(r):
            if ch!='.': img[y0+j,x0+OX+i]=COL[ch]
    return img
HEAD_F=[
'.......##########.......',
'.....##oooooooooo##.....',
'....#oooooooooooooo#....',
'....#oooooooooooooo#....',
'...#oooooooooooooooo#...',
'...#oooooooooooooooo#...',
'...#oooooooooooooooo#...',
'...#oooooooooooooooo#...',
'...#ooBBBBooooBBBBoo#...',
'..#oooooooooooooooooo#..',
'..#ooo####oooo####ooo#..',
'.#ooooWhEWWooWWhEWoooo#.',
'#ooooWWEEWWooWWEEWWoooo#',
'#ooooWWEEWWooWWEEWWoooo#',
'#oooooWWWWWooWWWWWooooo#',
'#oooooooooooooooooooooo#',
'.#oooooooooooooooooooo#.',
'..#ooooooo#oo#ooooooo#..',
'...#poooooo##oooooop#...',
'...#oooooooooooooooo#...',
'...#oooooooooooooooo#...',
'....#ooooMMMMMMoooo#....',
'....#poooooooooooop#....',
'....#poooooooooooop#....',
'.....#poooooooooop#.....',
'......##oooooooo##......',
'........#qqqqqq#........',
'........#oooooo#........',
'........#oooooo#........']
assert all(len(r)==24 for r in HEAD_F) and all(r.replace('h','E')==r.replace('h','E')[::-1] or 'E' in r for r in HEAD_F)
def back_of(rows,keep=()):
    # the same head from behind: its outline, nothing inside it but the line where the skull meets the neck (and any soft line asked to stay)
    out=[]
    for j,r in enumerate(rows):
        s=''
        for i,ch in enumerate(r):
            if ch=='.': s+='.'
            elif i==0 or i==len(r)-1 or r[i-1]=='.' or r[i+1]=='.' or (j==0) or rows[j-1][i]=='.' or (j+1<len(rows) and rows[j+1][i]=='.'): s+='#'
            elif (j,i) in keep: s+='q'
            else: s+='o'
        out.append(s)
    return out
def load_head_q():
    a=np.array(Image.open(os.path.join(HERE,'head_q.png')).convert('RGBA')); inv={v[:3]:k for k,v in COL.items()}
    rows=[]
    for y in range(13,42):                   # (where the head sits in head_q.png: the drawing's own rows and columns, not the body's)
        rows.append(''.join(inv[tuple(a[y,x,:3])] if a[y,x,3]>127 else '.' for x in range(29,53)))
    return rows
HEAD_Q=load_head_q()                         # the drawn 3/4 head, exactly as it is
def skull_base(rows,j=26):
    r=rows[j]; a=r.index('#'); b=r.rindex('#'); rows[j]=r[:a+1]+'q'*(b-a-1)+r[b:]; return rows
HEAD_B=skull_base(back_of(HEAD_F))
_qm=[r[::-1] for r in HEAD_Q]                # the 3/4 head from behind is its mirror image: the far ear's soft line stays
HEAD_QB=skull_base(back_of(_qm))
def render(parts,order,pairs,orient,details,head):
    own=np.full((H,WW),-1)
    for i,n in enumerate(order): own[parts[n]]=i
    hm=head[:,:,3]>0; U=(own>=0)|hm
    p=np.pad(U,1); hole=~U&p[:-2,1:-1]&p[2:,1:-1]&p[1:-1,:-2]&p[1:-1,2:]      # a single empty pixel shut in on all four sides belongs to the part behind
    for y,x in zip(*np.where(hole)):
        c=[v for v in (own[y,x-1],own[y,x+1]) if v>=0]
        if c: own[y,x]=min(c)
    U=(own>=0)|hm
    img=np.zeros((H,WW,4),np.uint8); img[own>=0]=MAIN
    p=np.pad(U,1); edge=U&~(p[:-2,1:-1]&p[2:,1:-1]&p[1:-1,:-2]&p[1:-1,2:]); img[edge&(own>=0)]=DARK
    soft=np.zeros_like(U)
    for a,b in pairs:
        A=own==order.index(a); B=np.pad(own==order.index(b),1)
        soft|=A&(B[:-2,1:-1]|B[2:,1:-1]|B[1:-1,:-2]|B[1:-1,2:])&~edge
    img[soft]=SOFT
    line=edge|soft; lp=np.pad(line,1); ep=np.pad(edge,1)
    for i,n in enumerate(order):
        M=(own==i)&~line
        if n=='neck': continue                                         # the neck's own shading is part of the head drawing
        sh=M&(ep[2:,1:-1] if orient.get(n)=='h' else lp[1:-1,2:])      # under a level arm; down the right side of everything upright
        img[sh]=MID
    for (x,y,c) in details:
        X=x+OX
        if own[y,X]>=0 and order[own[y,X]]!='neck' and not line[y,X]: img[y,X]=c
    img[hm]=head[hm]
    return Image.fromarray(img,'RGBA')
# ---------- THE BARE SHIN ----------
# The leg in the raw art (and the child's leg drawn by rule after it) is the tool's standard TROUSER leg with skin painted on it: below the knee it falls
# nearly straight, as cloth does, and the two legs stand two columns apart from the front and on each other when turned. A bare leg is not that shape.
# As every original draws it (the cast pictures; today's body after its own taper pass), a bare shin stands clear of the other one and has a calf and
# an ankle. ONE RULE, for every body, size and view (rig.parts_rest applies it on the body's own rows, after a height's rows are taken out):
#   - The shin's own shape begins a few rows under the knee joint (adult: SHIN_FROM, where the originals' knee ends; a child: where its calf begins) and
#     runs to the row above the foot.
#   - The side that faces the other leg sits 2 columns in from the knee's own edge, and stays straight.
#   - The outer side carries the calf: it starts on the knee's edge and steps in one column three times, evenly spaced (the shin's rows in four runs as
#     equal as can be, the shorter ones first: the regular shin's 11 rows run 2, 3, 3, 3, as the originals do; under a 9-wide knee it is 7, 6, 5, 4 wide).
#   - A run is never a single row, so a shin too short for four runs has fewer steps (a small child's: one); and no row is narrower than SHIN_MIN
#     (outline, light, shade, outline), so a leg that reaches 4 stops there.
#   - Turned (3/4), the near leg is seen as from the front. The far leg is seen more from its side: it sits one column in on each side of its knee, and
#     its steps, counted up from the ankle, are on the side facing the near leg twice and then once on the far side (measured on the originals' far leg).
#   - Bare shins never touch: the far shin always stands at least one clear column from the near one (on a thin body, whose turned legs lie further over
#     each other, the far shin gives way).
# Only skin is drawn this way. Cloth does not cling to the calf: every garment is still made on the leg as it falls from the knee (the 'clad' leg, kept
# beside the bare pieces: landmarks.Parts.clad / .worn), and the foot is placed from that leg too, so feet and shoes stay where they are.
SHIN_FROM=5; SHIN_MIN=4
SHIN_FRONT=(0,2,'ooo'); SHIN_FAR=(1,1,'iio')      # columns in on the outer side, on the inner side (the side facing the other leg), and the side each step is on, from the ankle up
def shin(leg,lm,inner,rule=SHIN_FRONT,start=None,clear=None):
    # leg: one leg's shape; inner: 'R' if the side facing the other leg is its right side, else 'L'; start: the first row of the shin's own shape;
    # clear: the column of the other shin's edge that faces this one (this shin keeps one clear column from it)
    o=leg.copy(); start=lm.knee+SHIN_FROM if start is None else start; k=edges(leg,lm.knee); out_in,in_in,steps=rule
    a,b=(k[0]+out_in,k[1]-in_in) if inner=='R' else (k[0]+in_in,k[1]-out_in)
    if clear is not None: a,b=(a,min(b,clear-2)) if inner=='R' else (max(a,clear+2),b)
    n=lm.ankle+2-start; ns=max(0,min(len(steps),n//2-1)); base,rem=divmod(n,ns+1); runs=[base]*(ns+1-rem)+[base+1]*rem
    at={start+sum(runs[:t+1]):steps[ns-1-t] for t in range(ns)}                      # the row each step is on -> its side (the top step is the last in the list)
    for y in range(start,lm.ankle+2):
        if y in at and b-a+1>SHIN_MIN:
            if (at[y]=='o')==(inner=='R'): a+=1
            else: b-=1
        keep=np.zeros_like(o[y]); keep[a:b+1]=True; o[y]&=keep
    return o
S=2                                           # at 3/4 the turned body sits 2 right, under the head and neck as the 3/4 drawing has them
def knee_row(legraw,lm):
    # the row the raw leg marks its knee on: looked for around the knee joint, one below it if the drawing has no mark
    a=m80(legraw)
    for y in range(lm.knee-3,lm.knee+5):
        e=edges(a,y)
        if e and tuple(legraw[y,e[0]+1,:3])==DARK[:3] and tuple(legraw[y,e[1]-1,:3])==DARK[:3]: return y
    return lm.knee+1
def build(body,lm=None):
    # lm: the landmark table of the body the raw art is drawn as (looked up by body unless given)
    lm=lm or LMK.for_body(body); out={'lm':lm}; sj=lm.shoulder_joint; te=lm.torso_end
    HEAD=lambda rows,x0:art(rows,x0,lm.head_top)
    A=m80(raw(body,'armL_f')); e=edges(A,lm.arm_top+10); px=(e[0]+e[1]+1)//2          # (ten rows down, the arm is at its settled width)
    # ---------- front ----------
    Tr=raw(body,'torso_f'); T=smooth(m80(Tr),lm.shoulder+2,lm.torso_end)
    if body=='regular': T=inset(T,[lm.bust-2],1,1); T=inset(T,range(lm.waist-4,lm.waist+4),1,1)                # the slight waist
    P=m80(raw(body,'hips_f'))
    if body=='pregnant':
        # THE BELLY COMES FORWARD, NOT OUT TO THE SIDES. From straight on (and from behind) the trunk is the frame alone: as wide as its chest all the way
        # down, its last rows stepping in a pixel a row to the hips. The belly is a round form on the front of that trunk (belly_front), drawn on it by
        # its underside and its shade (belly_marks); from behind it is not seen. (Before 5g the trunk itself was widened, exactly as far as the hanging
        # arms' outer edges: in front the arms hid all of it, and from behind, where the trunk lies over the arms, it was a wide back hiding the forearms.)
        ch=edges(T,lm.chest); pe=edges(P,te+1)
        for y in range(lm.chest+1,te+1):
            k=max(0,pe[0]-ch[0]-(te-y)); T[y,:]=False; T[y,ch[0]+k:ch[1]+1-k]=True
    LLr=raw(body,'legL_f'); LL=m80(LLr); LR=m80(raw(body,'legR_f'))
    step=range(lm.mid_thigh-2,lm.mid_thigh+2)                                           # the bare thigh narrows to the knee in two steps, not at a hem: four rows about the middle of the thigh
    LL=inset(LL,step,left=1); LR=inset(LR,step,right=1)
    xi=edges(LL,lm.ankle+1)[1]; fL=foot_front(xi,lm.floor); fR=fL[:,::-1].copy()
    aL=tarm(A,px,sj); U=sheet(T)|aL; aL|=bridge(U,px-6+OX,35+OX,sj+9); aR=mir(aL)
    parts={'legR':sheet(LR|fR),'legL':sheet(LL|fL),'pelvis':sheet(P),'torso':sheet(T),'armL':aL,'armR':aR,'neck':sheet(neckmask(36,43,lm))}
    order=['legR','legL','pelvis','torso','armL','armR','neck']; orient={'armL':'h','armR':'h'}
    ky=knee_row(LLr,lm); el=edges(LL,ky); er=edges(LR,ky)
    det=[(int(x),int(y),MID) for y,x in zip(*np.where(is_col(Tr,MID))) if y<=lm.shoulder+4]      # (the raw torso's own shade under the collarbone)
    det+=[(39,lm.navel,SOFT),(40,lm.navel,SOFT),(el[0]+1,ky,SOFT),(er[1]-1,ky,SOFT)]
    under=[(x-OX,y,{'line':SOFT,'shade':MID}[t]) for (y,x),t in belly_marks(belly_front(lm,parts['pelvis'])).items()] if body=='pregnant' else []   # (the belly's underside, on the proof sheet as in the pack)
    out['f']=render(parts,order,[('legL','legR')],orient,det+under,HEAD(HEAD_F,28))
    out['P']={'f':(parts,HEAD(HEAD_F,28),36,43),'b':(parts,HEAD(HEAD_B,28),36,43)}
    out['b']=render(parts,order,[('legL','legR')],orient,[(el[0]+1,ky,SOFT),(er[1]-1,ky,SOFT)],HEAD(HEAD_B,28))
    # ---------- 3/4 (facing right: the near side is on the left) ----------
    Tr=raw(body,'torso_q'); T=m80(Tr)
    if body=='pregnant': T[lm.navel,57]=True                                                    # the underside of the belly: an even slope
    T=smooth(T,lm.shoulder+2,lm.torso_end); Rt=edges(T,lm.chest-2)[1]; cols=[Rt-6,Rt-5,Rt-4]; T=cut_cols(T,cols,'R'); D=cut_cols(is_col(Tr,MID),cols,'R')
    if body=='regular': T=inset(T,[lm.bust-2],1,0); T=inset(T,range(lm.waist-4,lm.waist+4),1,1)
    P=m80(raw(body,'hips_q')); Rh=edges(P,lm.hip-4)[1]; P=cut_cols(P,[Rh-8,Rh-7,Rh-6],'R')
    LNr=raw(body,'legL_q'); LN=inset(m80(LNr),step,left=1); LF=inset(m80(raw(body,'legR_q')),step,right=1)
    fN=foot_side(edges(LN,lm.ankle+1)[0],lm.floor); fF=foot_side(edges(LF,lm.ankle+1)[0],lm.floor)
    aN=shift(tarm(A,px,sj),S); aF=shift(mir(tarm(A,px,sj)),-3+S); Ts=sheet(T,S)
    aN|=bridge(Ts|aN,px+S-6+OX,35+OX,sj+9); aF|=bridge(Ts|aF,79-px-3+S+6+OX,46+OX,sj+9)
    for y in range(sj-3,sj+4):                                                              # the far arm runs into the body with no notch under it
        e=edges(Ts,y); xs=np.where(aF[y,e[1]+1:])[0] if e else []
        if len(xs) and 0<xs[0]<=3: aF[y,e[1]+1:e[1]+1+xs[0]]=True
    Q={'armF':aF,'legF':sheet(LF|fF,-2+S),'legN':sheet(LN|fN,S),'pelvis':sheet(P,S),'torso':Ts,'armN':aN,'neck':sheet(neckmask(36,45,lm))}
    order=['armF','legF','legN','pelvis','torso','armN','neck']; orient={'armF':'h','armN':'h'}
    ky=knee_row(LNr,lm); en=edges(LN,ky); ef=edges(LF,ky); et=edges(T,lm.navel)
    det=[(int(x)+S,int(y),MID) for y,x in zip(*np.where(D)) if y<=lm.shoulder+4]
    det+=[((et[0]+et[1])//2+1+S,lm.navel,SOFT),(en[0]+1+S,ky,SOFT),(ef[1]-1-2+S,ky,SOFT)]
    out['q']=render(Q,order,[('legN','legF'),('torso','armF')],orient,det,HEAD(HEAD_Q,29))
    # from 3/4 behind the outline is the mirror image; what is nearer swaps over (the arm and leg that were far are now the near ones)
    QB={'armF':mir(Q['armN']),'legF':mir(Q['legN']),'legN':mir(Q['legF']),'pelvis':mir(Q['pelvis']),'torso':mir(Q['torso']),'armN':mir(Q['armF']),'neck':mir(Q['neck'])}
    det=[(79-(ef[1]-1-2+S),ky,SOFT),(79-(en[0]+1+S),ky,SOFT)]
    out['qb']=render(QB,order,[('legN','legF'),('torso','armF')],orient,det,HEAD(HEAD_QB,27))
    out['P']['q']=(Q,HEAD(HEAD_Q,29),36+S,45+S); out['P']['qb']=(QB,HEAD(HEAD_QB,27),79-45-S,79-36-S)
    # what the rig needs beside the standing parts: the hanging arm and the hand as drawn, where the limbs sit at 3/4, the shoulder's ball and slope
    hc=lambda s,view:np.where(m80(raw(body,'hand%s_%s'%(s,view))).any(0))[0]
    out.update(arm=A,hand=raw(body,'handL_f'),off={'f':{'armL':0,'armR':0,'legL':0,'legR':0},'q':{'armL':S,'armR':S-3,'legL':S,'legR':S-2}},
               shoulder_r=LMK.SHOULDER_R,slope=ADULT_SLOPE,jf=json.load(open(os.path.join(HERE,'raw_'+body,'info.json')))['info']['jf'],
               hand_centre=lambda s,view:(hc(s,view).min()+hc(s,view).max()+1)/2,belly=body=='pregnant')
    return out
# ---------- THE BELLY (the pregnant body) ----------
# A belly is a ball on the front of the trunk: as wide as the hips, its lowest row two above the torso's last (a row of the trunk shows under it).
# Seen from the front it does not change the outline: it reads by its underside, a round line low on the trunk between the hanging arms, and by the
# light's two rules: it turns away from the top-left light toward its lower right (a crescent of shade inside the line, on the right half only, thicker
# further right), and it overhangs what is below it (a row of shade under the line). Turned (3/4) it is in the outline, as the raw art draws it.
# From behind it is hidden by the body. Every row comes from the body's table and its hips: nothing here is a row number.
def belly_front(lm,pelvis):
    # pelvis: the hips' shape on the sheet. Returns the ball's shape on the sheet
    e=edges(pelvis,lm.torso_end+1); r=(e[1]-e[0]+1)/2-0.5; cx=(e[0]+e[1]+1)/2; cy=lm.torso_end-1-r
    Y,X=np.mgrid[0:pelvis.shape[0],0:pelvis.shape[1]]; return ((X+0.5-cx)**2+(Y+0.5-cy)**2)<=r*r+0.01
def belly_under(B):
    # the ball's underside, column by column: column -> (the first and the last row of its edge there, in the ball's lower half; how thick the crescent of
    # shade above the edge is there: nothing on the lit left half, one pixel, then two from halfway out to the right)
    xs=np.where(B.any(0))[0]; ys=np.where(B.any(1))[0]; cx=(xs[0]+xs[-1]+1)/2; r=(xs[-1]-xs[0]+1)/2; cy=(ys[0]+ys[-1]+1)/2; p=np.pad(B,1)
    rim=B&~(p[:-2,1:-1]&p[2:,1:-1]&p[1:-1,:-2]&p[1:-1,2:]); rim[:int(cy)]=False; out={}
    for x in xs:
        e=np.where(rim[:,x])[0]
        if len(e): out[int(x)]=(int(e[0]),int(e[-1]),0 if x+0.5<cx else 1 if x+0.5-cx<r/2 else 2)
    return out
def belly_marks(B):
    # on bare skin: {(row, column): 'line' | 'shade'}: the underside's line, the crescent above it, the row of shade below it
    U=belly_under(B); out={}
    for x,(y0,y1,k) in U.items():
        out[(y1+1,x)]='shade'
        for i in range(1,k+1): out[(y0-i,x)]='shade'
    for x,(y0,y1,k) in U.items():
        for y in range(y0,y1+1): out[(y,x)]='line'
    return out
ADULT_SLOPE=((0,2),(1,2),(2,2),(3,1),(4,1))   # rows below the arm's top, and how far in from the arm's settled outer edge its outer side sits there (rig.SHOULDER_SLOPE)
# ---------- CHILDREN (5a): bodies drawn by rule, not the adult with rows cut out ----------
# A child's body is written here as WIDTHS AND COLUMNS ONLY; every row comes from its landmark table (landmarks.CHILD, landmarks.SMALL).
# Shapes: a longer trunk on shorter legs, no waist (the small child's belly is a pixel wider than its chest), shoulders barely wider than the
# head (child) or as wide as it (small), a short neck, limbs that hardly taper, small hands and feet. Shading is the same single renderer (rig.whole).
#   half     the chest's half width (the chest is 2*half wide, about the body's centre line)
#   top      the shoulder line: the half width of each of the torso's first rows. It starts two pixels outside the neck and falls away two columns
#            a row (never wider than one pixel inside the trunk's side), so the shoulder is a slope, not a shelf (5b). The arm's own slope
#            (arm_slope, as rig.SHOULDER_SLOPE on the adult) carries the same line on down the upper arm: from the neck out, steps of 2, 2, 2, 1, 1, 0, 1 columns a row on the child.
#   belly    how much wider than the chest the trunk is from the waist down, each side
#   out      how many columns of the hanging arm stand outside the chest (the rest lies over it)
#   thigh, knee   the leg's width above the middle of the thigh, and from there to under the knee; the calf is one less (the legs part), the ankle two less
#   hand     the hand, its first row inside the forearm's own outline (as the adult's drawn hand has it); the screen-right hand is its mirror image
#   turn     at 3/4 the trunk is this much narrower on each side; near leg, near arm, far leg, far arm move by 'q'
KID_ARM=5                                     # (5 wide on both sizes: its shoulder ball is landmarks.KID_ARM_R)
KID={'child':dict(half=10,top=(6,8),belly=0,out=3,thigh=9,knee=8,turn=1,q=dict(armL=1,armR=0,legL=2,legR=0),
                  arm_slope=((0,3),(1,2),(2,1),(3,1)),
                  foot_f={-3:(-6,0),-2:(-7,0),-1:(-7,0),0:(-6,-1)},foot_s={-3:(0,6),-2:(-1,8),-1:(-1,9),0:(-1,9)},
                  hand=('..ooo..',
                        '#ooooo#',
                        '#oooop#',
                        '#oooop#',
                        '#o#o#p#',
                        '#o#o#p#',
                        '#o#o##.',
                        '.####..')),
     'small':dict(half=9,top=(6,8),belly=1,out=3,thigh=8,knee=8,turn=1,q=dict(armL=1,armR=0,legL=2,legR=0),
                  arm_slope=((0,2),(1,1),(2,1)),
                  foot_f={-2:(-5,0),-1:(-6,0),0:(-5,-1)},foot_s={-2:(0,5),-1:(-1,7),0:(-1,7)},
                  hand=('..ooo..',
                        '#ooooo#',
                        '#oooop#',
                        '#o#o#p#',
                        '#o#o##.',
                        '.####..'))}
def kid_inset(body,lm0=None):
    # a child's build comes from the adult builds: how far the adult body of that build stands in from the regular adult at the chest (thin: 1 each side)
    lm0=lm0 or LMK.BODIES[body]
    return edges(m80(raw(body,'torso_f')),lm0.chest)[0]-edges(m80(raw('regular','torso_f')),lm0.chest)[0]
def kid_build(body,size,lm=None,lm0=None):
    # body: the build (landmarks.KID_BUILDS); size: 'child' or 'small'; lm: the child's own table (looked up unless given)
    lm=lm or LMK.for_body(body,size); K=KID[size]; t=kid_inset(body,lm0); out={'lm':lm}; h=K['half']-t; C=W//2
    row=lambda m,y,a,b:m.__setitem__((y,slice(a,b+1)),True)
    def trunk(turn):
        T=np.zeros((H,W),bool); P=np.zeros((H,W),bool); k=h-turn
        for y in range(lm.shoulder,lm.torso_end+1):
            i=y-lm.shoulder; w=min(K['top'][i],k-1) if i<len(K['top']) else k+(K['belly'] if y>=lm.waist else 0); row(T,y,C-w,C-1+w)
        for y in range(lm.torso_end-1,lm.crotch+1):
            w=k+K['belly']-(0 if y<lm.hip else 1 if y<lm.crotch else 2); row(P,y,C-w,C-1+w)     # the pelvis turns under at the hip joint
        return T,P
    def leg():
        # the screen-left leg from straight on: its inner side on the centre line (a thin child's legs stand a pixel closer, as the thin adult's do)
        L=np.zeros((H,W),bool); xi=C-1+t
        for y in range(lm.torso_end+1,lm.ankle+2):
            w=K['thigh'] if y<=lm.mid_thigh else K['knee']
            if y>lm.ankle-2: row(L,y,xi-w+2,xi-1)                         # the ankle
            elif y>lm.knee+2: row(L,y,xi-w+1,xi-1)                        # the calf: the legs part
            else: row(L,y,xi-w+1,xi)
        return L
    def foot(L,table,side):
        e=edges(L,lm.ankle+1); x=e[1] if side=='in' else e[0]; F=np.zeros((H,W),bool)
        for dy,(a,b) in table.items(): row(F,lm.floor+dy,x+a,x+b)
        return F
    # ---------- front and behind ----------
    T,P=trunk(0); LL=leg(); LR=LL[:,::-1].copy(); fL=foot(LL,K['foot_f'],'in')
    parts={'legR':sheet(LR|fL[:,::-1]),'legL':sheet(LL|fL),'pelvis':sheet(P),'torso':sheet(T),'neck':sheet(neckmask(36,43,lm))}
    HEAD=lambda rows,x0:art(rows,x0,lm.head_top)
    out['P']={'f':(parts,HEAD(HEAD_F,28),36,43),'b':(parts,HEAD(HEAD_B,28),36,43)}
    # ---------- 3/4 and 3/4 behind: the trunk a little narrower, the limbs moved under the turned head, the feet side-on ----------
    T,P=trunk(K['turn']); d=K['q']; LN=shift_c(LL,d['legL']); LF=shift_c(LR,d['legR'])
    Q={'legF':sheet(LF|foot(LF,K['foot_s'],'out')),'legN':sheet(LN|foot(LN,K['foot_s'],'out')),'pelvis':sheet(P),'torso':sheet(T),'neck':sheet(neckmask(36,45,lm))}
    QB={'legF':mir(Q['legN']),'legN':mir(Q['legF']),'pelvis':mir(Q['pelvis']),'torso':mir(Q['torso']),'neck':mir(Q['neck'])}
    out['P']['q']=(Q,HEAD(HEAD_Q,29),36,45); out['P']['qb']=(QB,HEAD(HEAD_QB,27),79-45,79-36)
    # ---------- the hanging arm and the hand ----------
    x0=C-h-K['out']; A=np.zeros((H,W),bool); r=LMK.KID_ARM_R
    Yg,Xg=np.mgrid[0:H,0:W]; A[lm.arm_top:lm.wrist+2,x0:x0+KID_ARM]=True
    A&=(Yg+0.5>=lm.arm_top+r)|(((Xg+0.5-(x0+r))**2+(Yg+0.5-(lm.arm_top+r))**2)<=r*r+0.01)       # a round top: the shoulder ball
    hand=np.zeros((H,W,4),np.uint8); hr=K['hand']; hx=x0+(KID_ARM-len(hr[0]))//2                   # the hand centred on the arm
    for j,rw in enumerate(hr):
        for i,ch in enumerate(rw):
            if ch!='.': hand[lm.hand_end-len(hr)+1+j,hx+i]=COL[ch]
    zero={'armL':0,'armR':0,'legL':0,'legR':0}
    out.update(arm=A,hand=hand,off={'f':zero,'q':d},shoulder_r=r,slope=K['arm_slope'],shin_from=3,     # (shin_from: a child's calf begins three rows under its knee joint: see leg())
               jf=json.load(open(os.path.join(HERE,'raw_'+body,'info.json')))['info']['jf'],hand_centre=None,breast=False)   # (jf: the tool's own pivots for this build: it moves a thin body's limbs in itself)
    return out
def shift_c(m,dx):                            # a shape in the body's 80-wide frame moved dx columns
    o=np.zeros_like(m)
    if dx>0: o[:,dx:]=m[:,:-dx]
    elif dx<0: o[:,:dx]=m[:,-dx:]
    else: o=m.copy()
    return o
if __name__=='__main__':
    BODIES=['regular','thin','big','pregnant']; VIEWS=[('3/4 front','q'),('Front','f'),('3/4 behind','qb'),('Behind','b')]
    res={b:build(b) for b in BODIES}
    outdir=sys.argv[1] if len(sys.argv)>1 else HERE
    for b in BODIES:
        for _,k in VIEWS: res[b][k].save(os.path.join(outdir,'mannequin_%s_%s.png'%(b,k)))
    fnt=ImageFont.truetype('/usr/share/fonts/truetype/dejavu/DejaVuSans-Bold.ttf',22); BG=(207,214,223,255)
    y0,ch=8,114
    Z=5; Sh=Image.new('RGBA',(2*WW*Z+20,2*(ch*Z+40)+10),BG); d=ImageDraw.Draw(Sh)
    for i,(n,k) in enumerate(VIEWS):
        ox=10+(i%2)*WW*Z; oy=10+(i//2)*(ch*Z+40); d.text((ox+8,oy),n,fill=(34,34,51),font=fnt)
        Sh.alpha_composite(res['regular'][k].crop((0,y0,WW,y0+ch)).resize((WW*Z,ch*Z),Image.NEAREST),(ox,oy+30))
    Sh.save(os.path.join(outdir,'mannequin_regular_sheet.png'))
    Z=4; Sh=Image.new('RGBA',(120+4*WW*Z,40+4*(ch*Z+8)),BG); d=ImageDraw.Draw(Sh)
    for i,(n,k) in enumerate(VIEWS): d.text((120+i*WW*Z+12,8),n,fill=(34,34,51),font=fnt)
    for j,b in enumerate(BODIES):
        d.text((10,40+j*(ch*Z+8)+30),b.capitalize(),fill=(34,34,51),font=fnt)
        for i,(n,k) in enumerate(VIEWS): Sh.alpha_composite(res[b][k].crop((0,y0,WW,y0+ch)).resize((WW*Z,ch*Z),Image.NEAREST),(120+i*WW*Z,40+j*(ch*Z+8)))
    Sh.save(os.path.join(outdir,'mannequin_all_bodies.png')); print('ok')
