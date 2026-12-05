# Clothes for the rig: the same garments as garments.py, but made on the body AT REST (arms down), drawn whole once and split into
# the pieces the tool poses: top body, upper and lower sleeve, trouser seat, thigh and shin. 0 clear, 1 main, 2 shade, 3 line.
import numpy as np
import mann5 as M, garments as G
# Rows: every function works on ONE body and names its rows from that body's landmark table (landmarks.py). A function that is given the body's
# parts (p) reads the table from them (p.lm) and the joints from them (p.piv); one that is not is given the table itself as its first argument (lm).
# Nothing here knows the regular body's row numbers, and nothing is ever resized to another height: a garment for a short body is made on the short body.
H,WW,OX=M.H,M.WW,M.OX
BEHIND=None      # arms drawn behind the torso in this view (set by pack.py): a body garment's edge in front of them is an outline, not an inner line
INSIDE=None      # the body's own silhouette at rest (set by pack.py): where a garment's edge meets it, the line is an inner line (4), lighter than the outer one (3)
def split(P,order,group,band=None,band_on=None,marks=None):
    # one drawing rule for every garment, then cut back into pieces; what a piece hides under another is filled so nothing opens when it turns
    own=np.full((H,WW),-1)
    for i,n in enumerate(order): own[P[n]]=i
    Gm=own>=0; p=np.pad(Gm,1); hole=~Gm&p[:-2,1:-1]&p[2:,1:-1]&p[1:-1,:-2]&p[1:-1,2:]
    for y,x in zip(*np.where(hole)): own[y,x]=min(v for v in (own[y,x-1],own[y,x+1]) if v>=0)
    Gm=own>=0; p=np.pad(Gm,1); edge=Gm&~(p[:-2,1:-1]&p[2:,1:-1]&p[1:-1,:-2]&p[1:-1,2:])
    img=np.zeros((H,WW),np.uint8); img[Gm]=1
    if band is not None: img[(Gm if band_on is None else own==order.index(band_on))&band]=2
    g=np.full((H,WW),'',dtype=object)
    for i,n in enumerate(order): g[own==i]=group[n]
    seam=np.zeros_like(Gm); op=np.pad(own,1,constant_values=-1); gp=np.pad(g,1,constant_values='')
    for dx in (1,-1):
        o2=op[1:H+1,1+dx:WW+1+dx]; g2=gp[1:H+1,1+dx:WW+1+dx]; seam|=(own>=0)&(o2>=0)&(own>o2)&(g!=g2)
    seam&=~edge; line=edge|seam; lp=np.pad(line,1)
    ep=np.pad(edge,1); img[Gm&~line&ep[1:-1,2:]]=2                  # (shade beside the outer line only: a seam stays one pixel wide)
    if marks is not None: img[Gm&marks&~line]=2
    img[seam]=4; img[edge]=3                                        # (a seam is a line inside the figure: the softer inner line, by the rule, so it reads apart from shade and from a pattern)
    if INSIDE is not None:
        ins=INSIDE
        if BEHIND is not None and any(group[n] in('body','jacket') for n in order): ins=INSIDE&~BEHIND     # (an edge where the garment passes in front of something is the garment's outline)
        out=np.pad(~Gm&ins,1); img[edge&(out[:-2,1:-1]|out[2:,1:-1]|out[1:-1,:-2]|out[1:-1,2:])]=4
    spr={}
    for i,n in enumerate(order):
        m=P[n]|(own==i); s=np.zeros((H,WW),np.uint8); s[m]=1; mp=np.pad(m,1); s[m&~(mp[:-2,1:-1]&mp[2:,1:-1]&mp[1:-1,:-2]&mp[1:-1,2:])]=3
        v=own==i; s[v]=img[v]
        if group[n][:3] in('arm','leg') and group[n]!='legseat':        # a sleeve or a trouser leg is a round form of its own, as the limb in it: shade down its own right side
            import rig as R; limb=np.zeros_like(m)
            for n2 in order:
                if group[n2]==group[n]: limb|=P[n2]|(own==order.index(n2))
            R.side_shade(s,m,lambda t:t==1,2,limb)
        spr[n]=s
    return img,spr
CHARACTER=True   # the character pass: folds at the armpit, waist and elbow, a hem with turned corners, side shade on a bust. All computed from the body, so every top, body and view gets them
NECKS=('crew','v','deep','square','open','hood','plain','sweet')
FULL=(-OX,WW-OX-1)   # a whole row: a strapless top is cut straight across above its neckline
# The neck openings, measured off the original drawings row by row (first and last column of bare skin, regular body, in the tool):
# they are the originals' own shapes, not shapes worked out afresh. f = front, q = 3/4. At 3/4 the neck is columns 36 to 45.
# Each is keyed by rows BELOW THE SHOULDER LINE (0 = lm.shoulder), so a neckline hangs from the shoulders of whatever body wears it.
NECK_ROWS={
 'crew':  {'f':{0:(36,43),1:(35,44),2:(36,43),3:(38,41)},                                   'q':{0:(36,45),1:(36,45),2:(37,44),3:(39,42)}},
 'v':     {'f':{0:(36,43),1:(36,43),2:(36,43),3:(37,42),4:(38,41),5:(39,40)},             'q':{0:(36,45),1:(37,44),2:(37,44),3:(38,43),4:(39,42),5:(40,41)}},
 'deep':  {'f':{0:(33,46),1:(33,46),2:(34,45),3:(34,45),4:(35,44),5:(36,43),6:(38,41)},  'q':{0:(34,47),1:(34,47),2:(35,46),3:(35,46),4:(36,45),5:(37,44),6:(39,42)}},
 'square':{'f':{0:(36,43),1:(35,44),2:(35,44),3:(35,44),4:(35,44)},                        'q':{0:(36,45),1:(36,45),2:(36,45),3:(36,45),4:(36,45)}},
 'open':  {'f':{0:(36,43),1:(37,42),2:(37,42),3:(38,41),4:(39,40)},                        'q':{0:(37,44),1:(38,43),2:(38,43),3:(39,42),4:(40,41)}},
 'hood':  {'f':{0:(37,42),1:(38,41),2:(38,41),3:(39,40),4:(39,40)},                        'q':{0:(38,43),1:(39,42),2:(39,42),3:(40,41),4:(40,41)}},
 'plain': {'f':{0:(36,43),1:(36,43),2:(36,43),3:(37,42),4:(38,41),5:(39,40)},             'q':{0:(36,44),1:(37,44),2:(38,43),3:(39,42),4:(40,41)}},   # the base top's own V, shared by tops with no collar of their own
 'sweet': {'f':{0:FULL,1:FULL,2:FULL,3:FULL,4:(36,43),5:(37,42),6:(38,41),7:(39,40)},
           'q':{0:FULL,1:FULL,2:FULL,3:FULL,4:(37,48),5:(38,48),6:(39,46),7:(39,46),8:(40,45),9:(42,44)}},   # the sweetheart: strapless, its top edge four rows below the shoulder line with a dip between the breasts (Sophia's dress)
}
BACK_ROWS={'sweet':{0:FULL,1:FULL,2:FULL,3:FULL}}                  # behind, a strapless top is straight across at the same height
def neck_cut(lm,view,na,nb,neck):
    cut=np.zeros((H,WW),bool); SH=lm.shoulder
    rows=NECK_ROWS[neck][view] if view in('f','q') else BACK_ROWS.get(neck)
    if rows is None: cut[SH,na+OX:nb+OX+1]=True; return cut                     # behind: one straight row
    for dy,(a,b) in rows.items(): cut[SH+dy,max(0,a+OX):b+OX+1]=True
    return cut
# A neckline is worn where it fits. Two of them are wider than a small body's shoulders or need a bust to hold them up; such a body wears the nearest
# neckline that fits it under the same name (the tool asks by name, and need not know):
#   a neckline that would leave less than two pixels of cloth beside it on some row (no strap) -> the next narrower one
#   a strapless neckline on a body without breasts                                              -> the square one
NARROWER={'deep':'v','sweet':'square'}
def neck_for(p,view,na,nb,neck,body):
    # body: the top's own body (high-necked) on this figure. Returns the name of the neckline to cut
    if neck=='sweet': return neck if p.breast else NARROWER[neck]
    if neck not in NARROWER or view not in('f','q'): return neck
    cut=neck_cut(p.lm,view,na,nb,neck)
    for y in np.where(cut.any(1))[0]:
        xs=np.where(cut[y])[0]
        if body[y].any() and min(body[y,:xs[0]].sum(),body[y,xs[-1]+1:].sum())<2: return NARROWER[neck]
    return neck
def on_shoulders(a,lm,front=None):
    # a drawing that stands on the shoulders (a collar copied from the originals, a turtleneck's band) is as wide as an adult's shoulders. It is worn
    # only by a body it stands on: seen from the front, no more than two of its pixels (the hood's two corners) may lie off the figure from the
    # shoulder line down. A body with narrower shoulders goes without it until one is drawn for it. front: (the same drawing from the front, the
    # figure's silhouette from the front); pack.py measures once per body and passes the verdict as a bool
    return a if front else np.zeros_like(a)
def stands_on(a,lm,inside):
    b=a>0; b[:lm.shoulder]=False; return int((b&~inside).sum())<=2
def _d8(m):
    p=np.pad(m,1); o=m.copy()
    for dy in (0,1,2):
        for dx in (0,1,2): o|=p[dy:dy+H,dx:dx+WW]
    return o
def neck_rim(lm,view,na,nb,neck,body):
    # how the originals draw a neckline: a full-strength line hugging the opening, doubled on the lit (left) side, a shade pixel beside it
    # on the right, and a shade band under the bottom of the opening
    cut=neck_cut(lm,view,na,nb,neck); a=np.zeros((H,WW),np.uint8); cloth=body&~cut; rim=_d8(cut)&cloth; c=(na+nb+1)/2+OX; SH=lm.shoulder
    if neck=='sweet':                                                      # the sweetheart, as Sophia's dress draws it: the edge is the cut's own soft line; the near breast is
        for y in range(SH+5,SH+10):                                        # a form of its own, so two pixels of shade run down its right side beside the dip (the dip's rows under its top edge)
            xs=np.where(cut[y])[0]
            if len(xs) and len(xs)<WW//2:
                for x in (xs[0]-2,xs[0]-3):
                    if cloth[y,x]: a[y,x]=2
        return a
    ys=np.where(cut.any(1))[0]; low=ys[-1]
    under=_d8(_d8(cut))&cloth&~rim; under[:low+1]=False; a[under]=2
    xs=np.where(rim[low])[0]
    if len(xs): a[low,xs[0]-1]=2; a[low,xs[-1]+1]=2
    for y,x in zip(*np.where(rim)):
        if y>SH and x+0.5<c and cut[y,x+1] and cloth[y,x-1] and not rim[y,x-1]: a[y,x-1]=3
        if y>SH and x+0.5>c and cut[y,x-1] and cloth[y,x+1] and not rim[y,x+1]: a[y,x+1]=2
    a[rim]=3
    return a
COLLAR_ART={                                                           # the originals' own collars, copied pixel for pixel: # line, + shade, o the garment's highlight tone
                                                                       # (the number: its first row, counted from the shoulder line: a collar stands one row above the shoulders)
 'open':(-1,['..###........###..','###oo........oo###','.#ooo#......#ooo#.','..#ooo......ooo#..','...#oo#....#oo#...','....##o#..#o##....','......######......']),
 'hood':(-1,['....###........###....','..###.##......#+.###..','###....##....#+....###','#.#....##....#+....###','...##..+#....#+..##...','.....###......###.....','........++##++........']),
}
def collar_art(lm,view,na,nb,kind):
    dy0,rows=COLLAR_ART[kind]; y0=lm.shoulder+dy0; a=np.zeros((H,WW),np.uint8); c=(na+nb+1)//2+OX; x0=c-len(rows[0])//2
    cut=neck_cut(lm,view,na,nb,kind)
    for j,r in enumerate(rows):
        for i,ch in enumerate(r):
            if ch!='.' and not cut[y0+j,x0+i]: a[y0+j,x0+i]={'#':3,'+':2,'o':5}[ch]
    return a
def tank_cut(lm,body,sides='LR',na=None,nb=None):
    # a tank cut: the armholes scooped in from the side. Turned, only the near armhole shows: the far side stays a straight edge
    # with the far arm behind it, as the original draws it (a far scoop would show the far arm inside the garment)
    cut=np.zeros((H,WW),bool)
    for y in range(lm.shoulder,lm.armpit+1):                                             # from the shoulder line to the armpit: shallow at the strap (so a strap is never thinner than two pixels),
        ed=M.edges(body,y); k=2 if y<=lm.shoulder+2 else 3 if y<=lm.armpit-4 else 2 if y<=lm.armpit-2 else 1          # deepest in the middle, closing over the last rows above the armpit
        if ed:
            kl=kr=k
            if na is not None and y<=lm.shoulder+1:                                        # (a strap is never thinner than two pixels: on the two rows of the round neck's rim, one pixel
                kl=max(0,min(k,(na+OX-1)-2-ed[0])); kr=max(0,min(k,ed[1]-((nb+OX+1)+2)))   # outside the neck each way, two pixels of cloth stay)
            if 'L' in sides: cut[y,ed[0]:ed[0]+kl]=True
            if 'R' in sides: cut[y,ed[1]-kr+1:ed[1]+1]=True
    return cut
# ---- A BELLY (the pregnant body: p.belly, see landmarks.Parts and mann5.belly_front). Clothes follow it by three rules, the same in every view:
#   on the hips    trousers and a skirt sit UNDER the belly: they are made on the hips alone (hips), and where the belly is a form on the trunk (from
#                  the front) it lies over them: it is cut out of them (their edge there is an inner line), and it drops a row of shade on them (under_belly)
#   over the trunk a top or a dress hangs over the belly and shows it by its shade, with no line: the cloth under the belly's underside is in its shade
#                  down to the hem, and the belly turns from the light toward its lower right (belly_shade). This takes the place of the top's own
#                  'lower part turns under' band: on this body the belly is what turns under
#   turned         the belly is in the trunk's outline, and a garment made from the trunk has it by itself
def has_belly(p): return p.belly is not None and bool(p.belly.any())
def hips(p):
    U=p['torso']|p['pelvis']
    if p.belly is None: return U
    U=p['pelvis'].copy(); e=M.edges(U,p.lm.torso_end+1); U[p.lm.waistband:p.lm.torso_end+1,e[0]:e[1]+1]=True      # (the hips' own width, carried up to the waistband)
    return U
def under_belly(p,S):
    # S: a finished piece (tones) that the belly lies over: the row under the belly's edge takes shade
    B=p.belly; e=np.zeros_like(B); e[1:]=B[:-1]&(S[1:]>0); d=np.zeros_like(B); d[1:]=e[:-1]; S[d&(S==1)]=2
def belly_shade(p,body):
    # the shade of a garment's body that hangs over the belly: where the cloth is below the belly's underside (beside the belly: below its middle), and the crescent
    B=p.belly; U=M.belly_under(B); band=np.zeros_like(B); ys=np.where(B.any(1))[0]; mid=(ys[0]+ys[-1]+1)//2
    for x in np.where(body.any(0))[0]:
        if x in U:
            y0,y1,k=U[x]; band[y1+1:,x]=True; band[y0-k+1:y0+1,x]=k>0
        else: band[mid:,x]=True
    return band&body
def top(p,view,na,nb,sleeve,hem='hip',neck='v',only=None,sfit='regular',far=True):
    # p: the body's parts at rest (rig.parts_rest names, L = screen left). sleeve: none, short, long
    # far: turned, the body runs on at the far shoulder to meet the far sleeve (False: the body as it is with no sleeve to meet: see pack.py, 'bare')
    lm=p.lm; HEM=G.hems(lm)[hem]; core=p['torso']|p['pelvis']; core=core.copy(); core[HEM+1:]=False; core[:lm.shoulder]=False
    SH,PIT,piv=lm.shoulder,lm.armpit,p.piv
    body=G.grow_x(core); body[HEM+1:]=False; G.hang(body,PIT-1,HEM)                   # (it hangs from just above the armpit)
    # the waist: a top hangs from the chest, but it is not a box: over the rows where the body itself is narrowest it comes in a pixel each side, and goes
    # back out over the hips. Taken from the body, so a body with no waist (big, pregnant) gets none, and a top that ends at or above the waist is left alone
    wd={y:M.edges(core,y)[1]-M.edges(core,y)[0] for y in range(PIT+2,HEM-2) if M.edges(core,y)}; ch=M.edges(core,lm.chest)     # (looked for from below the armpit to above the hem, against the chest's width)
    if wd and ch and min(wd.values())<=ch[1]-ch[0]-2:
        for y,w in wd.items():
            if w==min(wd.values()):
                e=M.edges(body,y); body[y,e[0]]=False; body[y,e[1]]=False
    X=np.arange(WW)[None,:]; Y=np.arange(H)[:,None]; XX=np.arange(WW); nh=(nb-na+1)/2; c=(na+nb)/2+OX
    if neck!='high': body&=~neck_cut(lm,view,na,nb,neck)                                 # (the tool cuts the neck out of the one high-necked body: see neck_cut)
    P={'body':body}; group={'body':'body'}; smark=np.zeros((H,WW),bool); bmark=np.zeros((H,WW),bool)   # marks on the sleeves, marks on the body
    if far and view in('q','qb'):                                                       # turned: the far shoulder runs on behind the neck to the far arm (mirrored at 3/4 behind)
        fxq=piv['shoulderR'][0] if view=='q' else WW-piv['shoulderL'][0]
        for y,toq in ((SH,int(fxq)-2),(SH+1,int(fxq))):                                    # (following the shoulder's slope: each row ends inside the one below)
            ed=M.edges(body,y)
            if not ed: continue
            if view=='q' and toq>ed[1]: body[y,ed[1]:toq+1]=True
            if view=='qb' and WW-1-toq<ed[0]: body[y,WW-1-toq:ed[0]+1]=True
    nw=3 if neck_for(p,view,na,nb,'deep',body)=='deep' else 1                          # how far outside the neck the widest neckline this body wears reaches (the deep one: three columns; without it, the round neck's rim: one)
    import rig as R
    for s in 'LR':
        if sleeve=='none': continue
        u=p['uarm'+s]; l=p['larm'+s]; ys=np.where((u|l).any(1))[0]; y0,y1=ys[0],ys[-1]
        end=y1 if sleeve=='long' else y0+round({'short':0.37,'elbow':0.55,'34':0.78}[sleeve]*(y1-y0))
        ex,ey=piv['elbow'+s]; arm=u|l; lft=np.where(arm.any(0))[0].mean()<(na+nb)/2+OX      # (lft: this arm is on the screen's left, so its outer side is its left)
        # the sleeve, as the original sleeves draw it: over the shoulder it lies on the arm's own sloping outline (not let out), and from below the slope it is let
        # out a pixel down to the cuff, where it comes back in to the arm for its last rows. So the outline starts in at the shoulder, eases out, hangs, and
        # tucks at the wrist: never one straight line. baggy: the same, widening down the forearm (outside by two, inside by one), gathered back in at the cuff
        whole=G.grow_x(arm); ao=M.edges(arm,y0+10); ao=ao[0] if lft else ao[1]             # (ao: the arm's settled outer edge)
        def clamp(m,y,off):                                                               # nothing of the sleeve lies further out than the arm's settled edge + off on this row
            if lft: m[y,:max(0,ao-off)]=False
            else: m[y,ao+off+1:]=False
        if sfit=='baggy':
            cuff=end-1 if sleeve in('34','long') else end+1               # (a short baggy sleeve has no gathered cuff: it just stands wider)
            for y in range(int(ey)-4,end+1):
                e=M.edges(whole,y)
                if not e or y>=cuff: continue
                k=min(2,(y-int(ey)+4)//4+1); a0,b0=(e[0]-k,e[1]+(1 if y>int(ey) else 0)) if lft else (e[0]-(1 if y>int(ey) else 0),e[1]+k)
                whole[y,a0:b0+1]=True
        elif sleeve in('34','long'):
            for y in range(end-3,end+1): clamp(whole,y,0)                                 # the cuff: back in to the arm
        for y in range(y0+len(p.slope),y0+len(p.slope)+4): clamp(whole,y,0)               # below the slope (the body's own: p.slope) the sleeve is still on the arm's edge for four rows, then let out
        whole[end+1:]=False                                                               # the sleeve is one tube, cut at the elbow by the joint standard on the arm's own pivot
        if sleeve in('34','long'): us,ls,_=R.joint(whole,ey,ex)
        if CHARACTER and sleeve in('34','long'):                                          # the elbow: a crease on the side that folds
            e=M.edges(whole,int(ey)); lf=np.where(whole.any(0))[0].mean()<(na+nb+1)/2+OX
            if e:
                for i in range(2): smark[int(ey),(e[1]-1-i) if lf else (e[0]+1+i)]=True
        else: us,ls=whole,None
        sx,sy=piv['shoulder'+s]; rr=p.shoulder_r+1                                       # the shoulder: the arm's own ball, one pixel bigger, so the sleeve's top is round like the arm's
        us|=(((X+0.5-sx)**2+(Y+0.5-sy)**2)<=rr*rr+0.01)&(Y+0.5<=sy)
        # the cap lies on the arm's own sloping shoulder: on each row of the slope it reaches exactly as far out as the arm does (the body's own slope, p.slope: the one
        # place the slope is written), so no pixel of the arm's outline stands out beside it; its one row above the arm is a pixel further in again
        clamp(us,y0-1,-(p.slope[0][1]+1))
        for dy,inset in p.slope: clamp(us,y0+dy,-inset)
        us[:y0-1]=False
        outer=-1 if np.where(us.any(0))[0].mean()<(na+nb)/2+OX else 1
        if sleeve in('short','elbow'):                                                    # a short sleeve stands off the arm: its last rows flare a pixel outward, with a hem line
            for y in range(end-3,end+1):
                ed=M.edges(us,y)
                if ed: us[y,(ed[0]-1) if outer<0 else (ed[1]+1)]=True
            smark|=us&(Y==end-2)
        if view in('f','q'): us&=~((X>=na+OX-nw)&(X<=nb+OX+nw)&(Y<PIT-1))                  # (never inside the neck opening, however wide: nw)
        P['us'+s]=us; group['us'+s]='arm'+s
        if ls is not None: P['ls'+s]=ls; group['ls'+s]='arm'+s
    sl=lambda s:[k for k in ('us'+s,'ls'+s) if k in P]
    order=['body']+sl('R')+sl('L') if view=='f' else sl('R')+sl('L')+['body'] if view=='b' else sl('R')+['body']+sl('L') if view=='q' else sl('L')+['body']+sl('R')
    if CHARACTER:
        for y,k in ((HEM,2),(HEM-1,1)):                                                # the hem's corners are rounded: two pixels off the last row, one off the row above
            ed=M.edges(body,y)
            if ed and ed[1]-ed[0]>8: body[y,ed[0]:ed[0]+k]=False; body[y,ed[1]-k+1:ed[1]+1]=False
        mid=(na+nb+1)/2+OX
        for s in 'LR':
            arm=p['uarm'+s]|p['larm'+s]; left=np.where(arm.any(0))[0].mean()<mid; over=view=='f' or (view=='q' and s=='L') or (view=='qb' and s=='R')
            def vx(y):                                                                 # where the body's cloth first shows on this side: beside the arm if the arm lies on it, else its own edge
                e=M.edges(arm,y) if over else None
                if e: return e[1]+1 if left else e[0]-1
                e=M.edges(body,y); return (e[0]+1 if left else e[1]-1) if e else None
            d=1 if left else -1
            for i,n in enumerate((3,2,1)):                                             # the armpit: a fold drawn as a wedge, thick where the cloth bunches at the side,
                x=vx(PIT+i)                                                            # thinning to a point as it runs in and down (a single-pixel line reads as noise)
                if x is not None and HEM>PIT+4:
                    for j in range(n): bmark[PIT+i,x+d*(i+j)]=True
            for y,n in ((lm.waist-2,3),(lm.waist-1,1)):                                # the waist: one pinch from each side, three pixels tapering to one, just above the waist
                x=vx(y)
                if x is not None and HEM>=y+3:
                    for i in range(n): bmark[y,x+d*i]=True
    band=G.curve_band(body,PIT+1,HEM-round((HEM-SH)*0.27),HEM)&body                 # (the lower 27% of the top, shoulder line to hem, turns under)
    if has_belly(p): band=belly_shade(p,body)                                         # (over a belly: the belly's own shade)
    if only=='body': P={'body':body}; order=['body']                                 # the body piece is drawn by itself, so one body serves every sleeve
    smark=bmark if only=='body' else smark
    spr=split(P,order,group,band,'body',smark)[1]
    if only=='sleeves': order=[k for k in order if k!='body']; spr={k:spr[k] for k in order}
    return spr,order
def trousers(p,length,kind='reg'):
    lm=p.lm; WAIST=lm.waistband; END=G.legs(lm)[length]; seat=hips(p).copy(); seat[:WAIST]=False; seat[lm.crotch+1:]=False; seat=G.grow_x(seat); seat[lm.crotch+1:]=False; G.hang(seat,WAIST,lm.hip)     # (the seat hangs over the top of the hip; below that the thigh's round top takes over, so a lifted leg still shows no square corner)
    if has_belly(p): seat&=~p.belly                                    # (the belly lies over the seat: see hips)
    import rig as R
    whole={s:(p.worn('thigh'+s)|p.worn('calf'+s)).copy() for s in 'RL'}                 # (the leg cloth hangs on, not the bare shin: Parts.worn)
    for m in whole.values(): m[:WAIST]=False; m[END+1:]=False
    U=whole['R']|whole['L']; gap=np.zeros_like(U)
    for y in range(H):
        ed=M.edges(U,y)
        if ed: gap[y,ed[0]:ed[1]+1]=~U[y,ed[0]:ed[1]+1]
    new=G.grow_x(U)&~U&~gap
    if kind=='slim': new[:]=False                                      # slim: the leg's own shape; classic: let out a pixel; wide: let out, then hanging straight from the hip
    for s in 'RL':                                                    # let out on the outside only: each new pixel goes to the leg beside it
        mp=np.pad(whole[s],1); whole[s]=whole[s]|(new&(mp[1:-1,:-2]|mp[1:-1,2:]))
    mid=np.where(seat.any(0))[0].mean()
    if kind=='reg':                                                   # regular trousers hang: below the hip's curve the outside falls straight (it does not step in again at the knee or cling to
        for s in 'RL':                                                # the shin), and below the knee the inside falls straight too, so the two legs stay together with a seam between, not a gap
            L=whole[s]; left=np.where(L.any(0))[0].mean()<mid; far=None; inn=None; ky=int(p.piv['knee'+s][1])
            for y in range(lm.mid_thigh-1,END+1):                      # (from just above the middle of the thigh, where the bare thigh has begun to narrow: see the step in mann5.build)
                ed=M.edges(L,y)
                if not ed: continue
                far=(ed[0] if left else ed[1]) if far is None else min(far,ed[0]) if left else max(far,ed[1])
                a,b=(far,ed[0]) if left else (ed[1],far); L[y,a:b+1]=True
                if y>=ky:
                    inn=(ed[1] if left else ed[0]) if inn is None else max(inn,ed[1]) if left else min(inn,ed[0])
                    a,b=(ed[1],inn) if left else (inn,ed[0]); L[y,a:b+1]=True
    if kind=='wide':
        for s in 'RL':
            L=whole[s]; left=np.where(L.any(0))[0].mean()<mid; far=None
            for y in range(lm.crotch+2,END+1):
                ed=M.edges(L,y)
                if not ed: continue
                far=ed[0] if far is None and left else ed[1] if far is None else min(far,ed[0]) if left else max(far,ed[1])
                a,b=(far,ed[0]) if left else (ed[1],far); L[y,a:b+1]=True
    legs={}
    for s in 'RL':                                                    # each leg is one tube, cut at the knee by the joint standard on the leg's own pivot
        kx,ky=p.piv['knee'+s]
        if END>ky+2: legs['thigh'+s],legs['calf'+s],_=R.joint(whole[s],ky,kx)
        else: legs['thigh'+s]=whole[s]
    P={k:m for k,m in legs.items() if m.any()}; P['seat']=seat
    order=[k for k in ('thighR','calfR','thighL','calfL') if k in P]+['seat']
    group={k:('leg'+k[-1] if k!='seat' else 'legseat') for k in P}
    Y=np.arange(H)[:,None]; band=np.broadcast_to(Y==WAIST+2,(H,WW))                 # the waistband: one line
    # no line between the seat and a leg (one garment); a line where the near leg lies on the far one
    img,spr=split(P,order,{k:(group[k] if k!='seat' else 'seat') for k in P},band)
    if has_belly(p): under_belly(p,spr['seat'])
    return spr,order

def jackets(lm): return {'waist':lm.torso_end,'hip':lm.hip-1,'thigh':lm.mid_thigh,'long':lm.mid_shin}     # the row the jacket ends on (regular: 75, 81, 90, 104; the originals: a waistcoat at 75, a suit at 81)
def lower(p,on_hips=False):
    U=hips(p) if on_hips else p['torso']|p['pelvis']                             # (on_hips: a garment that starts at the waistband)
    for k in p:
        if k.startswith('thigh') or k.startswith('calf'): U=U|p.worn(k)
    U=U.copy()
    for y in range(p.lm.crotch+1,H):                                             # below the seat a hanging garment spans both legs
        ed=M.edges(U,y)
        if ed: U[y,ed[0]:ed[1]+1]=True
    return U
def skirt(p,length,flare=3):
    lm=p.lm; WAIST=lm.waistband; END=G.skirts(lm)[length]; U=lower(p,True); U[:WAIST]=False; U[END+1:]=False; S=G.grow_x(U); S[END+1:]=False; lo=hi=None; F0=lm.crotch+1      # (F0: the flare starts where the legs part)
    # the flare: a pixel wider each side four times down the thigh, evenly spaced, then every `flare` rows below the knee. (On the regular body the
    # thigh is twelve rows, so that is every third row all the way; on a shorter thigh the steps come closer and the skirt keeps its width at the knee)
    steps={F0+round(i*(lm.knee-F0)/4) for i in (1,2,3,4)}|set(range(lm.knee+flare,H,flare)) if flare else set()
    for y in range(WAIST,END+1):
        ed=M.edges(S,y)
        if not ed: continue
        lo=ed[0] if lo is None else min(lo,ed[0]); hi=ed[1] if hi is None else max(hi,ed[1])
        if y in steps: lo-=1; hi+=1
        S[y,lo:hi+1]=True
    Y=np.arange(H)[:,None]; band=G.curve_band(S,WAIST+4,END-round((END-WAIST)*0.27),END)|np.broadcast_to(Y==WAIST+2,(H,WW))
    if has_belly(p): S&=~p.belly                                                    # (the belly lies over the skirt's top: see hips)
    P={'skirt':S}; spr=split(P,['skirt'],{'skirt':'skirt'},band)[1]
    if has_belly(p): under_belly(p,spr['skirt'])
    return spr,['skirt']
# A breast, as the originals draw it on the regular body, is eleven rows from where it begins (level with the shoulder joint) down to the bust line.
# All breast art is written in those rows, counted from THE BUST LINE (0 = the bust line, -11 = where it begins), and put on a body by breast_rows:
# its upper rows (down to the row under the armpit) hang from the shoulder joint, its lower rows sit on the bust line. On a body whose chest is
# shorter, the plain rows in the middle that have no room are left out, so the top of the form and its underside are always whole.
BREAST=11; BREAST_UPPER=6
def breast_row(lm,dy):
    if dy<=BREAST_UPPER-BREAST: return lm.shoulder_joint+BREAST+dy     # hangs from the top
    y=lm.bust+dy; return y if y>lm.shoulder_joint+BREAST_UPPER else None  # sits on the bust line, if the upper rows have left it room
def breast_rows(lm,table):
    return {breast_row(lm,dy):v for dy,v in table.items() if breast_row(lm,dy) is not None}
# The dress's art, measured off Sophia's dress.
DRESS_BULGE={-10:1,-9:1,-8:2,-7:2,-6:2,-5:2,-4:2,-3:1,-2:1,-1:1,0:1}   # at 3/4 the far breast carries the outline out past the far side, by row
DRESS_FARW={-10:2,-9:2,-8:3,-7:3,-6:4,-5:4,-4:4,-3:4,-2:5,-1:6}   # at 3/4, the far side's shade (outline included) by row: a crescent round the far breast, thin at the top
def dress_lit(lm):
    # the dress's lit middle: its half-width (on a chest 28 wide) down to each row, top to bottom. Wide over the chest, closing under the bust,
    # open again over the ribs, pinched through the waist, narrowest over the belly, wider over the hips and thighs, narrow again above the knee
    return ((lm.bust-3,9),(lm.bust-2,8),(lm.bust-1,7),(lm.waist-4,8),(lm.waist+2,7),(lm.torso_end,6),(lm.knee-5,7),(None,6))   # (bust-1: the underside of the bust)
def dress(p,view,na,nb,length):
    # a fitted dress, one garment from the chest to the hem. Above the hips it follows the body (so it has the body's own waist); from the
    # seat down it hangs over both legs, and from the shin down it narrows a pixel each side (a pencil cut), the hem's corners turned.
    # Its curves are in the light: the arms hide the sides from the front, so the form reads from the lit middle, which pinches in at the
    # waist and opens again over the hips, the rest in shade on both sides. Neck and armholes are cut by the tool as for any top.
    lm=p.lm; END=G.skirts(lm)[length]+1; core=(p['torso']|p['pelvis']).copy(); core[:lm.shoulder]=False; U=lower(p); U[:lm.shoulder]=False   # (a dress ends a row below a skirt of its length, as Sophia's does)
    SEAT=lm.crotch                                                                      # (above the seat's last row it follows the body; from it down, it hangs)
    up=G.grow_x(core)|G.grow_x(U); up[SEAT:]=False; lo=G.grow_x(U); lo[:SEAT]=False; lo[END+1:]=False; G.hang(lo,SEAT,END)
    ws=M.edges(U,SEAT)[1]-M.edges(U,SEAT)[0]; shin=next((y for y in range(SEAT,END+1) if M.edges(U,y) and M.edges(U,y)[1]-M.edges(U,y)[0]<ws-3),END+1)   # where the leg narrows to the shin (a mini ends above it)
    for y in range(shin,END+1):
        e=M.edges(lo,y)
        if e: lo[y,e[0]]=False; lo[y,e[1]]=False
    e=M.edges(lo,END); lo[END,e[0]:e[0]+3]=False; lo[END,e[1]-2:e[1]+1]=False              # (the hem: its last row turns under, three in from each side)
    body=up|lo; body[END+1:]=False
    chw=(M.edges(body,lm.chest)[1]-M.edges(body,lm.chest)[0]+1)/2; k=chw/14                  # (another body: the light keeps its proportion)
    band=np.zeros((H,WW),bool); LIT=dress_lit(lm); bulge=breast_rows(lm,DRESS_BULGE) if p.breast else {}; farw=breast_rows(lm,DRESS_FARW) if p.breast else {}      # (the far breast's outline and shade: only on a body with breasts)
    for y in range(lm.shoulder,END+1):
        e=M.edges(body,y)
        if not e: continue
        lit=next(w for r,w in LIT if r is None or y<=r)-(1 if y>=END-1 else 0); hw=lit*k; mid=(e[0]+e[1])/2
        xs=np.arange(e[0],e[1]+1)
        if view=='q':                                                                    # turned, as the original: lit from three in past the near arm (deeper toward the waist)
            an=M.edges(p['uarmL']|p['larmL'],y)                                          # to three in from the far side, which the far breast carries out (see dress_fit)
            a0=an[1]+(3 if y<=lm.waist else 4 if y<=lm.navel else 5) if an and y<lm.torso_end else e[0]+5
            a1=e[1]+bulge.get(y,0)-farw.get(y,3); band[y,xs[(xs<a0)|(xs>a1)]]=True
        else: band[y,xs[(np.abs(xs-mid)>hw) if view=='f' else (xs-mid>hw)]]=True        # (behind, nothing hides the sides: the usual light, shade down the right side only)
    if has_belly(p):                                                                    # over a belly: the belly is in the light, but for its crescent; the dress runs on below it, so its shade there is two rows
        band&=~p.belly
        for x,(y0,y1,k) in M.belly_under(p.belly).items(): band[y1+1:y1+3,x]=True; band[y0-k+1:y0+1,x]=True
    P={'body':body}
    return split(P,['body'],{'body':'body'},band)[1],['body']
def dress_fit(p,view,body):
    # where the dress shows its figure against the arms, as Sophia's dress does: it marks each arm's innermost column (at rest) from the
    # chest to the hips (shade, and the softer line at the hips where it stands out most); at 3/4 the far breast carries the outline two pixels past
    # the far side. An add-on with the dress's body, UNDER the arms and sleeves (so an arm that moves passes over it, and at rest the arm covers its
    # column), worn with the dress only; from behind nothing of this shows.
    a=np.zeros((H,WW),np.uint8); lm=p.lm
    if view not in('f','q'): return a
    for s in ('L','R') if view=='f' else ('L',):
        arm=p['uarm'+s]|p['larm'+s]; inner='R' if s=='L' else 'L'
        for y in range(lm.shoulder+4,lm.torso_end):                                     # (from the strapless top edge to the end of the torso; the softer line from just above the waistband)
            e=M.edges(arm,y)
            if e and body[y].any() and not (view=='f' and y==lm.waist): a[y,e[1] if inner=='R' else e[0]]=4 if (view=='f' and y>=lm.waistband-1) else 2   # (the waist: where the original tucks in for a row)
    if view=='q' and p.breast:
        for y,d in breast_rows(lm,DRESS_BULGE).items():
                d1,d2=d-1,d; e=M.edges(body,y)
                if not e: continue
                for x in range(e[1],e[1]+d2): a[y,x]=2                                 # (the body's own edge is inside the form now: shade, the line moves out)
                a[y,e[1]+d2]=4
    return a
def jacket(p,view,na,nb,length,style='open'):
    # the jacket's body only (its sleeves are the character's sleeves), let out two pixels, as the original jackets draw it:
    #  open   a straight opening the width of the neck (wider at 3/4), a lapel crease on the left panel, a pocket flap, the collar rising beside the neck
    #  vest   a V closing at the chest, a line of buttons, the lower part in shade, a notch between the two points at the hem
    #  zip    closed to a round neck with a standing collar, a zip down the middle, a ribbed hem
    #  denim  a narrow straight opening, a chest pocket with its flap each side, a waistband
    # Light: each panel is shaded two pixels down its right side (beside the arm, where an arm lies over it); no band across the bottom
    # (the vest's lower part excepted, as the originals have it). Behind: the collar band, a seam down the middle, a shade row above the hem.
    lm=p.lm; HEM=jackets(lm)[length]; core=lower(p); core[HEM+1:]=False; core[:lm.shoulder]=False; SH=lm.shoulder
    body=G.grow_x(G.grow_x(core)); body[HEM+1:]=False; G.hang(body,lm.armpit-1,HEM)
    X=np.arange(WW)[None,:]; Y=np.arange(H)[:,None]; XX=np.arange(WW); nh=(nb-na+1)/2; c=(na+nb)/2+OX
    marks=np.zeros((H,WW),bool); band=np.zeros((H,WW),bool); lines=[]; lights=[]
    front=view in('f','q')
    if front:
        if style in('open','zip'):                                       # the collar stands a row above the shoulders beside the neck
            for x in list(range(na+OX-4,na+OX-1))+list(range(nb+OX+2,nb+OX+5)): body[SH-1,x]=True
        if view=='q': c+=2
        if style=='open':
            a,b=(na+OX,nb+OX) if view=='f' else (na+OX+2,nb+OX+5)
            body[SH-1:HEM+1,a:b+1]=False
            for y in range(SH+1,lm.bust+1): marks[y,na+OX-5]=True          # the lapel's crease, down to the bust line
            fy=HEM-5 if length!='long' else lm.knee-4                    # the pocket flap: a shade row across each panel
            marks[fy]=True
        elif style=='vest':
            for y in range(SH,lm.bust-1):                                # the V: the neck's width for three rows, then closing to a point above the bust line
                hw=nh+2 if y<SH+3 else 6-(y-SH-3)*0.55
                if hw>0: body[y,np.abs(XX-c)<hw]=False
            for y in range(lm.bust-1,HEM-1): marks[y,int(c)]=True
            for y in range(lm.bust+2,HEM-1,4): lines.append((y,int(c)-2))   # buttons, beside the closing line
            body[HEM-1:HEM+1,int(c)-1:int(c)+3]=False                    # the two points at the hem
            band|=G.curve_band(body,lm.armpit+1,HEM-9,HEM)
        elif style=='zip':
            c0=(na+nb)/2+OX                                              # (the neck opening is where the neck is; only the line down the front turns toward the way it faces)
            for y in range(SH,SH+3): body[y,np.abs(XX-c0)<nh+1-(1 if y==SH+2 else 0)]=False
            for y in range(SH+3,HEM): marks[y,int(c)]=marks[y,int(c)+1]=True
            for y in range(HEM-5,HEM): band[y]=True                        # the ribbed hem
            for y in range(HEM-4,HEM-1):
                for x in range(int(c)%3,WW,3): lights.append((y,x))
        else:                                                            # denim
            for y in range(SH,HEM+1):
                hw=nh+1-(y-SH) if y<SH+5 else 2
                body[y,np.abs(XX-c)<hw]=False
            py=lm.shoulder_joint                                         # the chest pockets: ten rows from the shoulder joint's row, the flap's lines on the first two and the fifth
            for x0 in (int(c)-9,int(c)+4):
                for y in range(py,py+10):
                    for x in range(x0,x0+7):
                        if y in(py,py+1,py+4,py+9) or x in(x0,x0+6): marks[y,x]=True
            marks[HEM-4]=True
        if view=='f':                                                    # the right arm lies over the right panel: its shade runs beside the arm
            arm=p['uarmR']|p['larmR']
            for y in range(SH,HEM+1):
                e=M.edges(arm,y)
                if e: band[y,e[0]-2:e[0]]=True
    else:
        body[SH-1,na+OX-4:nb+OX+5]=True                                  # the collar band across the back of the neck, its lower edge a line
        for x in range(na+OX-2,nb+OX+4): lines.append((SH+1,x))
        for y in range(SH+2,HEM-1): marks[y,int(c)+1]=True                  # the seam down the middle
        band[HEM-1]=True
    for y in range(SH,HEM+1):                                            # every panel: two pixels of shade down its right side; behind, one down the left too
        r=body[y]; xs=np.where(r)[0]
        for x in xs:
            if not r[x+1] and x-2>=0 and r[x-1] and r[x-2]: band[y,x-2]=True
            if not front and not r[x-1] and r[x+1]: band[y,x+1]=True
    P={'jacket':body}
    spr=split(P,['jacket'],{'jacket':'jacket'},band&body,None,marks)[1]
    S=spr['jacket']
    for y,x in lines:
        if S[y,x] in(1,2): S[y,x]=4
    for y,x in lights:
        if S[y,x]==2: S[y,x]=1
    return spr,['jacket']

def shoes(p):
    # a shoe is the foot let out by a pixel, up over the ankle; the sole stays on the ground line
    P={}
    for s in 'RL':
        f=(p.worn('foot'+s)|p.worn('calf'+s)).copy(); f[:p.lm.ankle-(p.lm.floor-p.lm.ankle)//3]=False; P['shoe'+s]=f      # (over the ankle by a third of the foot's height: two rows on an adult, one on a child)
    U=P['shoeR']|P['shoeL']; gap=np.zeros_like(U)
    for y in range(H):
        ed=M.edges(U,y)
        if ed: gap[y,ed[0]:ed[1]+1]=~U[y,ed[0]:ed[1]+1]
    new=G.grow_x(U)&~U&~gap                                           # let out on the outside only, so the two shoes never close up into one
    for k in list(P):
        mp=np.pad(P[k],1); P[k]=P[k]|(new&(mp[1:-1,:-2]|mp[1:-1,2:]))
    Y=np.arange(H)[:,None]; band=np.zeros((H,WW),bool)
    for m in P.values():
        b=np.where(m.any(1))[0][-1]; band|=m&(Y==b-1)                                 # the sole: a shade line above the ground line
    return split(P,['shoeR','shoeL'],{'shoeR':'R','shoeL':'L'},band)[1],['shoeR','shoeL']

# ---- details: small pieces laid over a garment piece. Each only re-tones pixels the piece already has (2 shade, 3 line), so they can be
# worn in any mix without drawing every mix: one small overlay per detail per piece.
def _inner(S): return (S==1)|(S==2)
def sleeve_ends(spr,order):
    out={}
    for s in 'LR':
        k='ls'+s if 'ls'+s in spr else 'us'+s
        if k not in spr: continue
        S=spr[k]; I=_inner(S); ys=np.where(S.any(1))[0]; e=ys[-1]
        if e-ys[0]<5: continue
        X=np.arange(WW)[None,:]; Y=np.arange(H)[:,None]; xs=np.where(I[e-1])[0]
        if not len(xs): continue
        o={n:np.zeros((H,WW),np.uint8) for n in ('cuff','rib','roll','shirt','buttons')}
        o['cuff'][I&(Y==e-2)]=2
        o['rib'][I&((Y==e-1)|(Y==e-2))&(X%2==0)]=4
        o['roll'][I&(Y==e-3)]=3; o['roll'][I&(Y==e-1)]=2
        o['shirt'][I&(Y==e-3)]=2; o['shirt'][e-1,(xs[0]+xs[-1])//2]=3
        bx=xs[0]+1 if xs.mean()<WW/2 else xs[-1]-1
        for y in (e-1,e-3):
            if I[y,bx]: o['buttons'][y,bx]=3
        for n,a in o.items(): out[(k,n)]=a
    return out
def trouser_details(lm,spr,order,view):
    out={}; X=np.arange(WW)[None,:]; Y=np.arange(H)[:,None]
    def new(k,n): return out.setdefault((k,n),np.zeros((H,WW),np.uint8))
    S=spr['seat']; I=_inner(S); t=np.where(S.any(1))[0][0]
    a=new('seat','belt'); a[I&((Y==t)|(Y==t+1))]=2; a[I&(Y==t+2)]=3
    a=new('seat','jeans'); xs=np.where(I[t+5])[0]
    if len(xs):
        if view in('f','q'):
            for i in range(5):
                for x in (xs[0]+4-i,xs[-1]-4+i):
                    if I[t+3+i,x]: a[t+3+i,x]=2
        else:
            c=(xs[0]+xs[-1])//2
            for x0 in (c-7,c+3):
                for y in range(t+5,t+10):
                    for x in range(x0,x0+5):
                        if (y in(t+5,t+9) or x in(x0,x0+4)) and I[y,x]: a[y,x]=2
    low={}
    for s in 'LR':
        for part in ('calf','thigh'):
            k=part+s
            if k in spr and s not in low: low[s]=k
        if 'thigh'+s in spr:
            T=spr['thigh'+s]; I=_inner(T); y0=np.where(T.any(1))[0][0]+9; xs=np.where(I[y0])[0] if y0<H else []
            if len(xs)>6:
                x0=xs[0]+1 if xs.mean()<np.where(spr['seat'].any(0))[0].mean() else xs[-1]-5
                # the pocket needs a thigh to sit on: at least three of its six rows on the thigh piece (cargo shorts end in it), and, where a shin piece lies
                # over the thigh at the knee, a thigh longer below the seat than the pocket is tall. A thigh too short for it (a child's in full-length trousers) has none.
                if int(I[y0:y0+6].any(1).sum())<3 or ('calf'+s in spr and lm.knee-lm.crotch<=6): continue
                a=new('thigh'+s,'cargo')
                for y in range(y0,y0+6):
                    for x in range(x0,x0+5):
                        if (y in(y0,y0+5) or x in(x0,x0+4)) and y<H and I[y,x]: a[y,x]=2
    for s,k in low.items():
        L=spr[k]; I=_inner(L); e=np.where(L.any(1))[0][-1]
        new(k,'turnup')[I&(Y==e-2)]=3
        new(k,'joggers')[I&((Y==e-1)|(Y==e-2))&(X%2==0)]=4
    for s,k in list(low.items()):                                     # a suit's crease: one straight line down the middle of each leg (one column for the whole leg, set where
        cx=None                                                       # the thigh is plain, so it does not wander where the thigh and shin pieces meet at the knee)
        for k2 in ('thigh'+s,'calf'+s):
            if k2 in spr:
                T=spr[k2]; a=new(k2,'crease')
                if cx is None:
                    xs=np.where(_inner(T)[lm.mid_thigh])[0] if _inner(T)[lm.mid_thigh].any() else []
                    if len(xs)>4: cx=(xs[0]+xs[-1])//2
                if cx is None: continue
                for y in range(lm.mid_thigh-1,H):
                    if T[y,cx] in(1,2) and _inner(T)[y].sum()>4: a[y,cx]=2
    return out

def _ring(cut,body,d):
    a=cut.copy()
    for _ in range(d): a=G.grow_x(G.grow_y(a)) if hasattr(G,'grow_y') else a
    b=cut.copy()
    for _ in range(d-1): b=G.grow_x(G.grow_y(b))
    return a&~b&body&~cut
FONT={'F':['111','100','110','100','100'],'I':['1','1','1','1','1'],'T':['111','010','010','010','010']}
def top_details(p,view,na,nb):
    lm=p.lm; SH,PIT=lm.shoulder,lm.armpit
    # what sits on a top's body. Keys: (name, hem or None). Every one only re-tones pixels the body has (2 shade, 3 line).
    out={}; X=np.arange(WW)[None,:]; Y=np.arange(H)[:,None]; nh=(nb-na+1)/2; c=(na+nb)/2+OX; cx=int(c)
    front=view in('f','q'); new=lambda:np.zeros((H,WW),np.uint8)
    hi=top(p,view,na,nb,'none','hip','high','body')[0]['body']; I=_inner(hi)|(hi==3)
    def box(a,x0,y0,w,h,t=2):
        for y in range(y0,y0+h):
            for x in range(x0,x0+w):
                if (y in(y0,y0+h-1) or x in(x0,x0+w-1)) and I[y,x]: a[y,x]=t
    if front:
        for nk in ('crew','v'):                                        # a trim: the band that follows the neckline, one pixel in from its edge
            a=new(); a[_ring(neck_cut(lm,view,na,nb,nk),I,2)]=2; out[(nk+'trim',None)]=a
        a=new(); vc=neck_cut(lm,view,na,nb,'v')                           # an open shirt collar: two points lying beside the V
        for i in range(5):
            for sgn in (-1,1):
                x=int(round(c+sgn*(nh+1-i+2.5))); y=SH+1+i
                if 0<=x<WW and I[y,x] and not vc[y,x]: a[y,x]=3
                x2=int(round(c+sgn*(nh+3.5)))
                if i<4 and I[y,x2] and a[y,x2]==0: a[y,x2]=2
        out[('collar',None)]=a
        a=new()
        for x in (cx-1,cx+2):                                          # hood strings: either side of the middle, starting under the opening
            for y in range(SH+6,SH+12): a[y,x]=3 if y>=SH+10 else 2      # (six rows, the last two their ends)
        out[('strings',None)]=a
        a=new()
        for y in range(SH+3,SH+13): a[y,cx]=3 if y in(SH+4,SH+7,SH+10) else 2      # a henley: a short buttoned opening below a round neck, ten rows, a button every third
        out[('henley',None)]=a
        B=lm.bust                                                      # pockets sit on the wearer's right, as the old ones do: on the chest, ending just above the bust line (the patch on it)
        def px(x,y0,h,under=0):                                        # a pocket's first column: where the originals have it, but not under the arm that hangs beside it (a narrow chest: the pocket moves in).
            arm=p['uarmL']|p['larmL']; e=[M.edges(arm,y) for y in range(y0,y0+h)]   # under: how many of its columns may lie under the arm (the patch pocket's outer line does, on the originals at 3/4)
            return max([x]+[e_[1]+1-under for e_ in e if e_ and e_[1]<cx])
        x=px(cx-8,B-5,5); a=new(); box(a,x,B-5,5,5); out[('pocket',None)]=a
        x=px(cx-9,B-6,7,1); a=new(); box(a,x,B-6,6,7); a[B-4,x+1:x+5]=2; out[('patch',None)]=a
        x=px(cx-8,B-5,5); a=new(); box(a,x,B-5,6,5); a[B-4,x:x+6]=3; out[('workpocket',None)]=a
        a=new()                                                        # cable knit: three broken lines down the chest
        for x in (cx-4,cx,cx+4):
            for y in range(SH+6,lm.waist+2):                           # (from under the neck to just below the waist)
                if (y-SH-6)%4!=3: a[y,x]=2
        out[('cable',None)]=a
        py=lm.waist-1; ph=min(8,lm.torso_end-1-py)                      # a hoodie's pouch: eight rows from just above the waist (fewer on a short trunk: it ends a row above a hip-length hem), its top corners cut
        a=new(); box(a,cx-7,py,14,ph); a[py,cx-7]=0; a[py,cx+6]=0; a[py+1,cx-7]=0; a[py+1,cx+6]=0; a[py+1,cx-6]=2; a[py+1,cx+5]=2; out[('pouch',None)]=a
        a=new(); x=cx-5                                                # the FIT print
        for ch in 'FIT':
            for j,r in enumerate(FONT[ch]):
                for i2,v in enumerate(r):
                    if v=='1': a[max(lm.bust-6,SH+8)+j,x+i2]=2      # (across the chest, its last row two above the bust line; on a short chest, clear of the deepest neckline's rim instead)
            x+=len(FONT[ch][0])+1
        out[('fit',None)]=a
        a=new()
        if not p.breast: pass                                                          # (a body without breasts has no bust detail: a child's)
        elif view=='q': breasts_q(lm,a,cx)                                             # turned: their own shape (see breasts_q)
        else: breasts(lm,a,cx,2,True,4,2)                                                 # breasts under cloth: the crescent in the darker line tone, shade under it
        out[('bust',None)]=a
    else:
        a=new(); a[I&(Y==SH+2)&(X>=na+OX-2)&(X<=nb+OX+2)]=3; out[('collar',None)]=a
        a=new()                                                        # behind: the crease down the middle of the back
        for y in range(PIT+2,lm.waist+3): a[y,cx]=2                    # (from below the shoulder blades to just under the waist)
        out[('backcrease',None)]=a
    for hem in G.HEM_NAMES:
        S=top(p,view,na,nb,'none',hem,'high','body')[0]['body']; I2=_inner(S); e=np.where(S.any(1))[0][-1]
        a=new(); a[I2&((Y==e-1)|(Y==e-2))&(X%2==0)]=4; out[('ribhem',hem)]=a   # (rib: the darker inner-line tone, so it shows on the shaded band)
        if front:
            for nm,btn in (('placket',True),('plainplacket',False)):
                a=new()
                for y in range(SH+9,e):                                # (from under the deepest neckline to the hem; a button every fifth row)
                    if I2[y,cx]: a[y,cx]=3 if btn and (y-SH-10)%5==0 else 2
                out[(nm,hem)]=a
    for k,a in list(out.items()): out[k]=np.where(I|(a==0),a,0).astype(np.uint8) if k[1] is None else a
    return out
def breasts(lm,a,cx,v,sides=False,cres=None,under=None):
    # each breast as the originals draw it (Sophia's dress, the busty tops): the inner tip turns up a row, the crescent underneath is six pixels in a
    # darker tone, and a shorter row of shade under it leaves the outer end lit, so the underside reads round and full, not hanging.
    cres=v if cres is None else cres; B=lm.bust                        # (B: the bust line, the crescent's row)
    for sgn in (-1,1):
        col=lambda i:(cx-2-i) if sgn<0 else (cx+3+i)                   # i = 0 at the inner end, counting outward
        a[B-1,col(-1)]=v
        for i in range(0,6): a[B,col(i)]=cres
        if under is not None:
            for i in range(1,5): a[B+1,col(i)]=under
        if sides and CHARACTER:                                        # under cloth the form also turns away at the side: shade up the outside, thicker lower down
            for y in breast_rows(lm,{dy:1 for dy in range(-BREAST,-2)}): a[y,col(7)]=v       # (from where the breast begins to two rows above the crescent)
def breasts_q(lm,a,cx):
    # at 3/4, both sit toward the way she faces, and each is shaded as a round form under one top-left light: the shade is a crescent, thin
    # where the form faces the light and widening round its lower side, so nothing runs as a straight band or a flat slab.
    # Near breast (cx-7 to cx): its outline comes down the outer side and arcs in along the underside, stepping 1, 1, then flat, fading as it
    # reaches the cleavage; a band of shade runs just inside the arc, widening toward the bottom. Under it, a short cast shadow on the body.
    # Far breast: its underside crescent (its side shade, widening downward, is the dress's light: DRESS_FARW); a short cast shadow under it.
    # Rows: written as rows from the bust line (0 = the row of the underside), put on the body by breast_row.
    P={}
    for dy in range(-BREAST,-2): P[(dy,-7)]=4 if dy>=-7 else 2                      # (the line shows only where the form turns away, its lower half; above, soft shade)
    P[(-2,-6)]=4; P[(-1,-5)]=4
    for dx in (-4,-3,-2): P[(0,dx)]=4
    for dx in (-1,0,-5,-6): P[(0,dx)]=2
    P[(-4,-6)]=2
    for dx in (-6,-5): P[(-3,dx)]=2
    for dx in (-5,-4): P[(-2,dx)]=2
    for dx in (-4,-3,-2): P[(-1,dx)]=2
    for dx in range(-6,-2): P[(1,dx)]=2
    for dx in range(5,12): P[(0,dx)]=2
    for dx in range(6,9): P[(1,dx)]=2
    for (dy,dx),t in P.items():
        y=breast_row(lm,dy)
        if y is not None: a[y,cx+dx]=t
def skin_bust(lm,view,na,nb):
    # breasts on the bare body: a shade curve under each and a soft line between; hidden wherever a top covers them
    a=np.zeros((H,WW),np.uint8)
    if view not in('f','q'): return a
    cx=int((na+nb)/2+OX)
    breasts(lm,a,cx,2); B=lm.bust
    for dy in range(-7,-2):                                            # cleavage: a soft line between them, five rows ending above the crescent, opening a little at the bottom
        y=breast_row(lm,dy)
        if y is not None: a[y,cx]=4; a[y,cx+1]=4 if dy>=-4 else a[y,cx+1]
    return a
def turtle(lm,view,na,nb):
    # an add-on, as the originals draw it: a wide ribbed band up the neck from the shoulders, lines at its sides, ribs in the shade tone
    w=9 if view in('f','b') else 8; c=(na+nb+1)//2+OX; a=np.zeros((H,WW),np.uint8)
    top=lm.neck_top-1                                                  # (from a row above the neck's top to a row below the shoulder line)
    for y in range(top,lm.shoulder+2):
        for x in range(c-w,c+w):
            a[y,x]=3 if x in(c-w,c+w-1) or y==top else (2 if (x-c)%2==0 else 1)
    return a
