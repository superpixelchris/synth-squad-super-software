# The rig proof: the mannequin cut into the parts the tool poses, drawn ONCE at rest as a whole figure and then split back into parts.
# A = those parts turned on their joints (what the tool does today).  B = the line worked out again after posing (reference only).
import numpy as np, os, sys, math
from PIL import Image, ImageDraw, ImageFont
import mann5 as M, landmarks as LMK
H,WW,OX=M.H,M.WW,M.OX; MAIN,MID,DARK,SOFT=M.MAIN,M.MID,M.DARK,M.SOFT
GROUP={'torso':'trunk','pelvis':'trunk','neck':'trunk','thighL':'legL','calfL':'legL','thighR':'legR','calfR':'legR','footL':'legL','footR':'legR',
       'uarmL':'armL','larmL':'armL','handL':'armL','uarmR':'armR','larmR':'armR','handR':'armR'}
def rows(m,a,b):
    o=m.copy(); o[:a]=False; o[b+1:]=False; return o
JX={}           # per bone: how far the rig's pivot moves from the tool's own, [dx,dy], in the tool's item coordinates (see PIVOTS.md)
SHOULDER_R=LMK.SHOULDER_R   # (the hip joint's row is the body's own: lm.hip)
OFFS={}         # how far each limb's centre line sits from the tool's pivots: the rig's joints are moved onto the centre line by this much
PIV={}          # the pivots for the view last built, in sheet coordinates: the discs are centred exactly where the rig turns. (A scratch copy:
                # the parts carry their own, p.piv, and garments read those, so two bodies can be worked on side by side)
def joint(limb,py,px=None):
    # THE JOINT STANDARD. A joint is a disc centred on the pivot, as wide as the limb there. Both halves own the whole disc.
    # The lower half lies on top. The upper half's round end carries its line, hidden at rest; the lower half's round start has none.
    # A disc turned about its own centre does not move, so the two halves stay sealed at any angle: bent, the outside of the joint
    # is the upper half's round end coming into view, and the inside is the lower half's edge crossing the upper: a crease.
    ed=M.edges(limb,py)
    if px is None: px=(ed[0]+ed[1]+1)/2
    r=max(px-ed[0],ed[1]+1-px)
    Y,X=np.mgrid[0:H,0:WW]; disc=(((X+0.5-px)**2+(Y+0.5-py)**2)<=r*r+0.01)&limb
    return (limb&(Y+0.5<py))|disc,(limb&(Y+0.5>py))|disc,(px,py,r)
def head_at(body,view,height='regular'):
    if height in LMK.DRAWN: return M.kid_build(body,height)['P'][view][1]                # (a child's head is put on its own table's head row)
    return LMK.HEIGHTS[height].lower(M.build(body)['P'][view][1])
def parts_rest(body,view,height='regular',lm=None):
    # returns the parts as landmarks.Parts: they carry the body's landmark table (.lm) and its pivots (.piv)
    # Another height: the whole limbs, trunk and hand of the regular figure have the height's rows taken out FIRST, and only then is the figure
    # cut into parts at that height's own joints. So every joint disc is round and centred on its pivot at every height.
    # A child (height 'child' or 'small': landmarks.DRAWN) is a body drawn by rule on its own table (mann5.kid_build); nothing is taken out of it.
    kid=height in LMK.DRAWN; r=M.kid_build(body,height,lm) if kid else M.build(body,lm)
    Ht=LMK.HEIGHTS[height]; lm=Ht.table(r['lm']); HIP_Y=lm.hip; P,head,na,nb=r['P'][view]; S=M.S if view=='q' else 0
    P={k:Ht.take(m) for k,m in P.items()}; head=Ht.lower(head)
    A=Ht.take(r['arm']); hand=Ht.take(r['hand']); hm=M.m80(hand); SHOULDER_R=r['shoulder_r']       # (the shoulder ball is half the arm's width on this body)
    assert lm.elbow==LMK.elbow_row(lm.arm_top,lm.wrist,SHOULDER_R),(lm.name,'elbow')
    def place(m,dx,flip=False):
        s=M.sheet(m,0); s=M.mir(s) if flip else s; return M.shift(s,dx)
    def placeimg(a,dx,flip=False):
        s=np.zeros((H,WW,4),np.uint8); s[:,OX:OX+M.W]=a; s=s[:,::-1].copy() if flip else s; o=np.zeros_like(s)
        if dx>0: o[:,dx:]=s[:,:-dx]
        elif dx<0: o[:,:dx]=s[:,-dx:]
        else: o=s
        return o
    off=r['off'][view]; dL,dR=off['armL'],off['armR']                    # where the limbs sit in this view (at 3/4: under the turned head)
    aL,aR=place(A,dL),place(A,dR,True); legA,legB=('legL','legR') if view=='f' else ('legN','legF')
    # THE BARE SHIN (mann5.shin): shaped here, on this body's own rows. C keeps the legs as they were: the leg a garment is made on (Parts.clad)
    C={legA:P[legA],legB:P[legB]}; s0=lm.knee+r.get('shin_from',M.SHIN_FROM); P=dict(P); P[legA]=M.shin(P[legA],lm,'R',start=s0)
    P[legB]=M.shin(P[legB],lm,'L',start=s0) if view=='f' else M.shin(P[legB],lm,'L',M.SHIN_FAR,s0,clear=M.edges(P[legA],s0)[1])
    # (a belly: from the front it is a form on the trunk, made on this height's own table and hips; in any other view an empty shape. See landmarks.Parts)
    belly=(M.belly_front(lm,P['pelvis']) if view=='f' else np.zeros((H,WW),bool)) if r.get('belly') else None
    p=LMK.Parts({},lm,None,SHOULDER_R,r['slope'],r.get('breast',True),r['hand_centre'] is None,r['off'][view],belly); Yg,Xg=np.mgrid[0:H,0:WW]; hips=[]
    jf=r['jf']
    PIV.clear()                                                           # a joint's column is the tool's own (then moved onto the limb's centre line); its row is the body's landmark
    for side in 'LR':
        for nm,key in (('elbow','arm%s_f'),('knee','leg%s_c'),('ankle','leg%s_f')): PIV[nm+side]=(jf[key%side][0]+off[key[:3]+side]+OX,getattr(lm,nm))
    OFFS.clear()
    for s,limb in (('R',P[legB]),('L',P[legA])):                          # a limb turns on its own centre line: knee and ankle discs share it
        ed=M.edges(limb,int(PIV['knee'+s][1])); c=(ed[0]+ed[1]+1)/2; OFFS['leg'+s]=c-PIV['knee'+s][0]; PIV['knee'+s]=(c,PIV['knee'+s][1]); PIV['ankle'+s]=(c,PIV['ankle'+s][1])
    for s,limb in (('R',aR),('L',aL)):
        ed=M.edges(limb,int(PIV['elbow'+s][1])); c=(ed[0]+ed[1]+1)/2; OFFS['arm'+s]=c-PIV['elbow'+s][0]; PIV['elbow'+s]=(c,PIV['elbow'+s][1])
    for s,leg in (('R',P[legB]),('L',P[legA])):
        th,rest,_=joint(leg,PIV['knee'+s][1],PIV['knee'+s][0]); cf,ft,_=joint(rest,PIV['ankle'+s][1],PIV['ankle'+s][0])
        hx=PIV['knee'+s][0]; ed=M.edges(leg,HIP_Y); hr=max(hx-ed[0],ed[1]+1-hx); hips.append((hx,hr))   # the hip: a ball on the leg's centre line, inside the pelvis
        ball=(((Xg+0.5-hx)**2+(Yg+0.5-HIP_Y)**2)<=hr*hr+0.01)&(P['pelvis']|leg)
        p['thigh'+s]=th|ball; p['calf'+s]=cf; p['foot'+s]=ft
        # the leg a garment is made on (mann5.shin: cloth falls from the knee, only skin shows the calf): cut at the same joints, kept beside the bare pieces
        cl=C[legB if s=='R' else legA]; thc,rest,_=joint(cl,PIV['knee'+s][1],PIV['knee'+s][0]); p.clad['calf'+s],p.clad['foot'+s],_=joint(rest,PIV['ankle'+s][1],PIV['ankle'+s][0])
        p.clad['thigh'+s]=thc|ball                                         # (a child's knee disc reaches down into its calf's first rows: its thigh piece has a clad form too)
        assert all(not (p[k+s]&~p.clad[k+s]).any() for k in ('thigh','calf','foot')),(body,view,height,s,'the bare leg lies inside the leg a garment is made on')
    pv=P['pelvis'].copy(); lo=min(h[0] for h in hips); hi=max(h[0] for h in hips)
    keep=(Yg+0.5<HIP_Y)|((Xg+0.5>=lo)&(Xg+0.5<=hi))
    for hx,hr in hips: keep|=((Xg+0.5-hx)**2+(Yg+0.5-HIP_Y)**2)<=hr*hr+0.01                              # the pelvis's lower corners follow the hip discs, so a lifted thigh shows no square corner
    p['pelvis']=pv&keep; p['torso']=P['torso']
    for s,arm,hd in (('R',aR,place(hm,dR,True)),('L',aL,place(hm,dL))):
        if s=='L': p['neck']=P['neck']
        u,l,_=joint(arm,PIV['elbow'+s][1],PIV['elbow'+s][0]); top=np.where(arm.any(1))[0][0]; sx,sy=PIV['elbow'+s][0],top+SHOULDER_R
        ball=(((Xg+0.5-sx)**2+(Yg+0.5-sy)**2)<=SHOULDER_R**2+0.01)&(Yg>=top)                           # the shoulder: a ball whose top is the top of the arm, so a raised arm keeps its shoulder
        ua=u|ball
        # the shoulder slopes, as the original arms draw it: the arm starts in at the top and its outer side steps out a pixel every two rows (two in, then
        # one in, then its full width), so the figure's shoulders fall away from the neck and nothing reaches full width on a shelf. It is drawn into the
        # resting shape, not turned at the joint: the pivot and every pose angle stay as they are
        left=np.where(ua.any(0))[0].mean()<WW/2; e=M.edges(arm,top+10); out=e[0] if left else e[1]
        for dy,inset in r['slope']:
            y=top+dy
            if left: ua[y,:out+inset]=False
            else: ua[y,out-inset+1:]=False
        p['uarm'+s]=ua; p['larm'+s]=l; p['hand'+s]=hd; PIV['shoulder'+s]=(sx,sy); PIV['hip'+s]=(PIV['knee'+s][0],HIP_Y)
    JX.clear()
    for s in 'LR':
        lim={'arm':off['arm'+s],'leg':off['leg'+s]}
        for bone,name,row in (('arm%s_u','shoulder',lm.shoulder_joint),('arm%s_f','elbow',lm.elbow),('leg%s_t','hip',lm.hip),('leg%s_c','knee',lm.knee),('leg%s_f','ankle',lm.ankle)):
            b=bone%s; JX[b]=[round(PIV[name+s][0]-OX-jf[b][0],2),round(PIV[name+s][1]-row,2)]      # (from the tool's own pivot: its column, on this body's joint row: see joint_rows)
        JX['arm%s_h'%s]=[JX['arm%s_f'%s][0],0]; JX['leg%s_toe'%s]=[lim['leg'],0]                             # the wrist is on the arm's centre line too; the toe goes with the body
        # the drawn hand is moved onto the arm's centre line (rule 6): by how far its own centre, where the tool draws it in this view, sits from the line.
        # (Not by how far the pivot moved: the tool's own pivots are not always on the centre of its own drawings. On the big body they sit a pixel
        # outside the hand and arm the tool draws, so moving the hand with the pivot set it a pixel off the arm, and a pixel of wrist showed beside it.)
        # (a child's hand is the generator's own drawing, already on the line: nothing to move)
        JX['arm%s_hand'%s]=[round(PIV['elbow'+s][0]-OX-r['hand_centre'](s,view),2),0] if r['hand_centre'] else [0,0]
    JX['head']=[-0.5,0] if view=='f' else [0,0]                                                           # the drawn head is centred half a pixel off its pivot in the symmetric views
    order=list(p) if view=='f' else ['uarmR','larmR','handR','thighR','calfR','footR','thighL','calfL','footL','pelvis','torso','neck','uarmL','larmL','handL']
    art={'handL':placeimg(hand,dL),'handR':placeimg(hand,dR,True)}
    ay,ey,hy,ky=lm.shoulder_joint,lm.elbow,lm.hip,lm.knee
    J={'armL':((26.5+dL+OX,ay),(26.5+dL+OX,ey)),'armR':((WW-1-(26.5+OX)+dR,ay),(WW-1-(26.5+OX)+dR,ey)),
       'legL':((33.5+S+OX,hy),(33.5+S+OX,ky)),'legR':((44.5+(S-2 if view=='q' else 0)+OX,hy),(44.5+(S-2 if view=='q' else 0)+OX,ky))}
    if kid: J={l+s_:(PIV[a+s_],PIV[b+s_]) for l,a,b in (('arm','shoulder','elbow'),('leg','hip','knee')) for s_ in 'LR'}   # (a child is posed on its own pivots)
    p.piv=dict(PIV); LMK.check(p,head)                                    # the table must describe the body just built
    return p,order,art,head,J
def joint_rows(lm):
    # the row the tool's own pivot for each bone sits on, on this body (the tool reads it from the pack; JX is counted from it)
    return {'arm_u':lm.shoulder_joint,'arm_f':lm.elbow,'arm_h':lm.wrist,'leg_t':lm.hip,'leg_c':lm.knee,'leg_f':lm.ankle,'leg_toe':lm.floor}
SHOULDER_SLOPE=M.ADULT_SLOPE   # rows below the arm's top, and how far in from the arm's settled outer edge its outer side sits there
def side_shade(s,m,is_main,shade,limb=None):
    # the light is from the top left: the pixel inside a limb's right edge is shade (two pixels where it is ten or more wide), where it is plain main tone.
    # The edge is the whole limb's (upper and lower piece together, at rest), not the piece's own: at a joint a piece ends in a round disc, and the
    # shade must run straight through the joint down the side of the limb, not round the disc
    L=m if limb is None else limb
    for y in range(H):
        xs=np.where(L[y])[0]
        if len(xs)<4: continue
        xr=xs[-1]; w=xr-xs[0]+1
        for x in ((xr-1,xr-2) if w>=10 else (xr-1,)):
            if m[y,x] and is_main(s[y,x]): s[y,x]=shade
def whole(p,order,art,head):
    own=np.full((H,WW),-1)
    for i,n in enumerate(order): own[p[n]]=i
    hm=head[:,:,3]>0; U=(own>=0)|hm; pd=np.pad(U,1); hole=~U&pd[:-2,1:-1]&pd[2:,1:-1]&pd[1:-1,:-2]&pd[1:-1,2:]
    for y,x in zip(*np.where(hole)):
        c=[v for v in (own[y,x-1],own[y,x+1]) if v>=0]
        if c: own[y,x]=min(c)
    U=(own>=0)|hm; pd=np.pad(U,1); edge=U&~(pd[:-2,1:-1]&pd[2:,1:-1]&pd[1:-1,:-2]&pd[1:-1,2:])
    img=np.zeros((H,WW,4),np.uint8); img[own>=0]=MAIN
    g=np.full((H,WW),'',dtype=object)
    for i,n in enumerate(order): g[own==i]=GROUP[n]
    soft=np.zeros_like(U); op=np.pad(own,1,constant_values=-1); gp=np.pad(g,1,constant_values='')
    for dy,dx in ((0,1),(0,-1),(1,0),(-1,0)):
        o2=op[1+dy:H+1+dy,1+dx:WW+1+dx]; g2=gp[1+dy:H+1+dy,1+dx:WW+1+dx]
        diff=(own>=0)&(o2>=0)&(own>o2)&(g!=g2)
        leg=np.isin(g.astype(str),['legL','legR'])&(g2.astype(str)=='trunk') | (g.astype(str)=='trunk')&np.isin(g2.astype(str),['legL','legR'])
        soft|=diff&~leg
    soft&=~edge; line=edge|soft; lp=np.pad(line,1)
    ep=np.pad(edge,1); img[(own>=0)&~line&ep[1:-1,2:]]=MID; img[soft]=SOFT; img[edge&(own>=0)]=DARK   # shade beside the outer line only: an inner line stays one pixel, so a symmetric view stays symmetric
    for n,a in art.items():
        v=(own==order.index(n)); k=v&(a[:,:,3]>0); img[k]=a[k]
    spr={}
    for i,n in enumerate(order):
        s=np.zeros((H,WW,4),np.uint8); m=p[n]
        if n in art: s=art[n].copy()
        else:
            s[m]=MAIN; mp=np.pad(m,1); s[m&~(mp[:-2,1:-1]&mp[2:,1:-1]&mp[1:-1,:-2]&mp[1:-1,2:])]=DARK
        v=own==i; s[v]=img[v]
        if n not in art and GROUP[n]!='trunk' and n!='neck':             # a limb is a round form of its own: shade down its own right side, whatever lies beside it
            # The thigh and the shin are shaded down the side of the leg without the foot (a foot is wider than the shin: it is a form of its own).
            # A foot is shaded down the side of the leg WITH the foot: below the ankle that is the foot's own side; above it, the round top of the
            # foot's ankle disc lies inside the shin, so its side is the shin's. (Taken from the foot piece alone, the disc's top rows, narrower
            # than the shin, each got a shade pixel of their own inside the ankle: the ankle specks, fixed in 5b.)
            limb=np.zeros_like(m)
            for n2 in order:
                if GROUP[n2]==GROUP[n] and n2 not in art and (n2[:4]!='foot' or n[:4]=='foot'): limb|=p[n2]
            side_shade(s,m,lambda t:tuple(t)==tuple(MAIN),MID,limb)   # (on the piece itself, so the shade goes with the limb when it is posed)
            k=v&(s[:,:,3]>0); img[k]=s[k]
        spr[n]=s
    B=getattr(p,'belly',None)
    if B is not None and B.any():                                        # a belly on the trunk: its underside's line and shade (mann5.belly_marks), on the torso's own main tone only.
        s=spr['torso']; v=own==order.index('torso')                      # (on the whole piece, also where an arm hides it at rest: an arm that moves away shows the rest of the curve)
        for (y,x),t in M.belly_marks(B).items():
            if p['torso'][y,x] and tuple(s[y,x])==tuple(MAIN): s[y,x]=SOFT if t=='line' else MID
        img[v]=s[v]
    img[hm]=head[hm]
    return Image.fromarray(img,'RGBA'),spr
def rot(a,piv,deg):
    if not deg: return a
    o=np.zeros_like(a); c,s=math.cos(math.radians(deg)),math.sin(math.radians(deg)); px,py=piv
    ys,xs=np.mgrid[0:H,0:WW]; sx=np.rint(px+(xs-px)*c+(ys-py)*s).astype(int); sy=np.rint(py-(xs-px)*s+(ys-py)*c).astype(int)
    ok=(sx>=0)&(sx<WW)&(sy>=0)&(sy<H); o[ok]=a[sy[ok],sx[ok]]; return o
def rotpt(pt,piv,deg):
    c,s=math.cos(math.radians(deg)),math.sin(math.radians(deg)); x,y=pt[0]-piv[0],pt[1]-piv[1]; return (piv[0]+x*c-y*s,piv[1]+x*s+y*c)
CH={'armL':('uarmL',('larmL','handL')),'armR':('uarmR',('larmR','handR')),'legL':('thighL',('calfL','footL')),'legR':('thighR',('calfR','footR'))}
def pose(d,J,ang):
    # d: part -> picture or mask; ang: limb -> (turn at the top joint, bend at the middle joint), degrees
    o=dict(d)
    for limb,(up,low) in CH.items():
        a,b=ang.get(limb,(0,0)); top,mid=J[limb]; mid2=rotpt(mid,top,a)
        o[up]=rot(d[up],top,a)
        for n in low: o[n]=rot(rot(d[n],top,a),mid2,b)
    return o
if __name__=='__main__':
    out=sys.argv[1] if len(sys.argv)>1 else M.HERE; body=sys.argv[2] if len(sys.argv)>2 else 'regular'
    POSES=[('At rest',{}),('T-pose',{'armL':(90,0),'armR':(-90,0)}),('Wave',{'armL':(25,20),'armR':(-140,-45)}),('Star',{'legL':(12,0),'legR':(-12,0),'armL':(40,0),'armR':(-40,0)})]
    fnt=ImageFont.truetype('/usr/share/fonts/truetype/dejavu/DejaVuSans-Bold.ttf',20); BG=(207,214,223,255); INK=(34,34,51); Z=4; y0,ch=4,118
    Sh=Image.new('RGBA',(len(POSES)*WW*Z,4*(ch*Z+34)),BG); d=ImageDraw.Draw(Sh); row=0
    for view,vn in (('f','Front'),('q','3/4 front')):
        p,order,art,head,J=parts_rest(body,view); W0,spr=whole(p,order,art,head); hd=Image.fromarray(head,'RGBA')
        rest=Image.new('RGBA',(WW,H))
        for n in order: rest.alpha_composite(Image.fromarray(spr[n],'RGBA'))
        rest.alpha_composite(hd); print(view,'parts put back together at rest = the whole drawing:',np.array_equal(np.array(rest),np.array(W0)))
        for meth in 'AB':
            for i,(pn,ang) in enumerate(POSES):
                if meth=='A':
                    ps=pose(spr,J,ang); im=Image.new('RGBA',(WW,H))
                    for n in order: im.alpha_composite(Image.fromarray(ps[n],'RGBA'))
                    im.alpha_composite(hd)
                else:
                    pm=pose({**p},J,ang); pa=pose(art,J,ang) if False else {k:pose({**{n:np.zeros((H,WW,4),np.uint8) for n in order},**art},J,ang)[k] for k in art}
                    im,_=whole(pm,order,pa,head)
                d.text((i*WW*Z+8,row*(ch*Z+34)+6),'%s · %s · %s'%(vn,pn,'parts turned' if meth=='A' else 'line redrawn after posing'),fill=INK,font=fnt)
                Sh.alpha_composite(im.crop((0,y0,WW,y0+ch)).resize((WW*Z,ch*Z),Image.NEAREST),(i*WW*Z,row*(ch*Z+34)+32))
            row+=1
    Sh.save(os.path.join(out,'rig_proof_%s.png'%body)); print('ok')
