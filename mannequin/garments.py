# Clothes made from the mannequin and nothing else. A garment is the body's own shape let out by a pixel, cut to a length,
# with the same line and light rules as the skin. No position numbers, no per-body or per-view corrections, no tidy pass.
# Rows: a garment's lengths and every row it is drawn on come from the landmark table of the body it is made for (lm, see landmarks.py).
import numpy as np, os, sys
from PIL import Image, ImageDraw, ImageFont
import mann5 as M
H,WW,OX=M.H,M.WW,M.OX
RED=((232,63,65,255),(192,23,69,255),(130,12,64,255))            # main, shade, line
BLUE=((40,75,187,255),(33,56,148,255),(20,34,106,255))
SLEEVES={'none':0,'cap':0.17,'short':0.37,'elbow':0.55,'long':1.0}   # how far along the arm, shoulder to wrist
# Lengths: the row a garment ends on, on the body whose landmarks are lm (the names, in order, are what the tool offers)
def hems(lm): return {'crop':lm.waist-2,'waist':lm.waistband-1,'hip':lm.torso_end,'long':lm.hip}        # the row the top ends on (regular: 63, 70, 75, 82)
def legs(lm): return {'shorts':lm.mid_thigh,'knee':lm.knee+2,'full':lm.ankle}                           # the row the trouser leg ends on (90, 99, 111)
def skirts(lm): return {'mini':lm.mid_thigh-1,'knee':lm.knee+2,'long':lm.ankle-2}                       # the row the skirt ends on (89, 99, 109)
HEM_NAMES=('crop','waist','hip','long')
GREY=((92,104,122,255),(64,74,92,255),(34,39,54,255))
GREEN=((62,158,118,255),(38,118,96,255),(22,70,70,255))
# (trousers and skirts start on lm.waistband; their band line is two rows below it)
def curve_band(body,y0,base,y1):
    # the lower part turns under, away from the light: its top edge curves up toward both sides, further on the side away from the light
    band=np.zeros((H,WW),bool)
    for y in range(y0,y1+1):
        ed=M.edges(body,y)
        if not ed: continue
        for x in range(ed[0],ed[1]+1):
            rise=max({1:3,2:2,3:1,4:1}.get(x-ed[0],0),{1:4,2:3,3:2,4:1,5:1}.get(ed[1]-x,0))
            if y>base-rise: band[y,x]=True
    return band
def grow_x(m):
    o=m.copy(); o[:,1:]|=m[:,:-1]; o[:,:-1]|=m[:,1:]; return o
def grow_y(m):
    o=m.copy(); o[1:]|=m[:-1]; o[:-1]|=m[1:]; return o
def cloth(P,order,seams,level,cols,band=None,marks=None):
    # one renderer for every garment: line on the garment's outer edge, a seam where one piece lies on another, shade away from the top-left light
    CM,CS,CD=cols; own=np.full((H,WW),-1)
    for i,n in enumerate(order): own[P[n]]=i
    G=own>=0; p=np.pad(G,1); hole=~G&p[:-2,1:-1]&p[2:,1:-1]&p[1:-1,:-2]&p[1:-1,2:]
    for y,x in zip(*np.where(hole)): own[y,x]=min(v for v in (own[y,x-1],own[y,x+1]) if v>=0)
    G=own>=0; p=np.pad(G,1); edge=G&~(p[:-2,1:-1]&p[2:,1:-1]&p[1:-1,:-2]&p[1:-1,2:])
    img=np.zeros((H,WW,4),np.uint8); img[G]=CM
    if band is not None: img[G&band]=CS
    seam=np.zeros_like(G)
    for a,b in seams:
        A=own==order.index(a); B=np.pad(own==order.index(b),1); seam|=A&(B[1:-1,:-2]|B[1:-1,2:])&~edge
    line=edge|seam; lp=np.pad(line,1); ep=np.pad(edge,1)
    for i,n in enumerate(order):
        Mk=(own==i)&~line; img[Mk&(ep[2:,1:-1] if n in level else lp[1:-1,2:])]=CS
    if marks is not None: img[G&marks&~line]=CS
    img[seam]=CS; img[edge]=CD
    return Image.fromarray(img,'RGBA')
def hang(body,y0,y1):
    # cloth hangs: going down it never tucks back in under something wider above it
    lo=hi=None
    for y in range(y0,y1+1):
        ed=M.edges(body,y)
        if not ed: continue
        lo=ed[0] if lo is None else min(lo,ed[0]); hi=ed[1] if hi is None else max(hi,ed[1]); body[y,lo:hi+1]=True
def top(parts,lm,na,nb,view,sleeve='short',hem='hip',neck='v',cols=RED,jacket=False):
    # (the T-pose proof garment: the arm is level, its rows run from four above the shoulder joint to four below)
    parts={k:v.copy() for k,v in parts.items()}; HEM=hems(lm)[hem]+(3 if jacket else 0); SH=lm.shoulder; SJ=lm.shoulder_joint
    far,near=('armF','armN') if 'armF' in parts else ('armL','armR')
    core=parts['torso']|parts['pelvis']; core[HEM+1:]=False; core[:SH]=False
    body=grow_x(grow_x(core) if jacket else core); body[HEM+1:]=False; hang(body,lm.armpit-1,HEM)
    e=M.edges(core,SJ); sl={}; X=np.arange(WW)[None,:]; Y=np.arange(H)[:,None]
    for n in (far,near):
        a=parts[n]; xs=np.where(a.any(0))[0]; s=a.copy(); f=SLEEVES[sleeve]
        if xs.mean()<(e[0]+e[1])/2: L=round(f*(e[0]-(xs[0]+9))); s[:,:e[0]-L]=False; s[:,e[0]+3:]=False
        else: L=round(f*((xs[-1]-9)-e[1])); s[:,e[1]+L+1:]=False; s[:,:e[1]-2]=False
        s[SJ+5:]=False; sl[n]=grow_y(s) if f else np.zeros_like(s)
    c=(na+nb)/2+OX; marks=None; nh=(nb-na+1)/2; XX=np.arange(WW)
    if view in('f','q') and jacket:                                                   # worn open: a deep V that runs on down as a gap, and a lapel line beside it
        c+=2 if view=='q' else 0; marks=np.zeros((H,WW),bool)
        for y in range(SH,HEM+1):
            hw=max(1.0,nh+2-(y-SH)*0.5); cut=np.where(np.abs(XX-c)<hw)[0]; body[y,cut]=False
            if SH+2<=y<=SH+2*(nh+1): marks[y,cut[0]-3]=True; marks[y,cut[-1]+3]=True
        for n in sl: sl[n]&=~((X>=na+OX-2)&(X<=nb+OX+2)&(Y<SJ))
    elif view in('f','q'):
        c+=1 if view=='q' else 0
        for y in range(SH,SH+6 if neck=='v' else SH+3):                              # a V six rows deep, or a round neck of three
            hw=nh+1-(y-SH)*(1.0 if neck=='v' else 0.0)-(1 if neck!='v' and y==SH+2 else 0)
            body[y,np.abs(XX-c)<hw]=False
        for n in sl: sl[n]&=~((X>=na+OX-1)&(X<=nb+OX+1)&(Y<SJ))
    else:
        body[SH,na+OX:nb+OX+1]=False
        if jacket: marks=(Y==SH+2)&(X>=na+OX-2)&(X<=nb+OX+2)                              # the collar's lower edge
    order=[far,'body',near] if 'armF' in parts else ['body',far,near]
    seams=[('body',far),(near,'body')] if 'armF' in parts else [(far,'body'),(near,'body')]
    band=curve_band(body,lm.armpit+1,HEM-round((HEM-SH)*0.27),HEM)
    return cloth({far:sl[far],'body':body,near:sl[near]},order,seams,{far,near},cols,band,marks)
def skirt(parts,lm,view,length='knee',flare=3,cols=GREEN):
    # one piece: the seat let out by a pixel, hanging from the hips over both legs, widening a pixel each side every few rows
    parts={k:v.copy() for k,v in parts.items()}; END=skirts(lm)[length]; WAIST=lm.waistband; F0=lm.crotch+1      # (F0: the flare starts where the legs part)
    U=parts['torso']|parts['pelvis']
    for n in parts:
        if n.startswith('leg'): U|=parts[n]
    U[:WAIST]=False; U[END+1:]=False; S=grow_x(U); S[END+1:]=False; lo=hi=None
    for y in range(WAIST,END+1):
        ed=M.edges(S,y)
        if not ed: continue
        lo=ed[0] if lo is None else min(lo,ed[0]); hi=ed[1] if hi is None else max(hi,ed[1])
        if flare and y>F0 and (y-F0)%flare==0: lo-=1; hi+=1
        S[y,lo:hi+1]=True
    Y=np.arange(H)[:,None]; band=curve_band(S,WAIST+4,END-round((END-WAIST)*0.27),END)|(Y==WAIST+2)
    return cloth({'skirt':S},['skirt'],[],set(),cols,band)
def trousers(parts,lm,view,length='full',cols=BLUE):
    parts={k:v.copy() for k,v in parts.items()}; END=legs(lm)[length]; WAIST=lm.waistband; SEAT=lm.crotch+1         # (SEAT: the seat ends with the pelvis)
    a,b=('legF','legN') if 'legF' in parts else ('legR','legL')                         # b lies in front of a
    seat=parts['torso']|parts['pelvis']; seat[:WAIST]=False; seat[SEAT:]=False; seat=grow_x(seat)
    la,lb=parts[a],parts[b]
    for m in (la,lb): m[:WAIST]=False; m[END+1:]=False
    U=la|lb; gap=np.zeros_like(U)
    for y in range(H):
        ed=M.edges(U,y)
        if ed: gap[y,ed[0]:ed[1]+1]=~U[y,ed[0]:ed[1]+1]
    new=grow_x(U)&~U&~gap; na_=new&(np.pad(la,1)[1:-1,:-2]|np.pad(la,1)[1:-1,2:]); la=la|na_; lb=lb|(new&~na_)
    seat[SEAT:]=False
    X=np.arange(WW)[None,:]; Y=np.arange(H)[:,None]
    band=(Y==WAIST+2)                                                                   # the waistband: one line
    return cloth({a:la,b:lb,'seat':seat},[a,b,'seat'],[(b,a)],set(),cols,band)
def dress(r,k,**kw):
    parts,head,na,nb=r['P'][k]; im=r[k].copy(); lm=r['lm']                              # (the body's own landmark table, from mann5.build)
    if kw.get('legs'): im.alpha_composite(trousers(parts,lm,k,kw['legs']))
    if kw.get('skirt'): im.alpha_composite(skirt(parts,lm,k,kw['skirt'],kw.get('flare',3)))
    if kw.get('sleeve'): im.alpha_composite(top(parts,lm,na,nb,k,kw['sleeve'],kw.get('hem','hip'),kw.get('neck','v')))
    if kw.get('jacket'): im.alpha_composite(top(parts,lm,na,nb,k,'long',kw.get('jhem','hip'),cols=GREY,jacket=True))
    hc=head.copy(); hc[lm.shoulder:]=0; im.alpha_composite(Image.fromarray(hc,'RGBA')); return im
if __name__=='__main__':
    BODIES=['regular','thin','big','pregnant']; VIEWS=[('3/4 front','q'),('Front','f'),('3/4 behind','qb'),('Behind','b')]
    out=sys.argv[1] if len(sys.argv)>1 else M.HERE
    fnt=ImageFont.truetype('/usr/share/fonts/truetype/dejavu/DejaVuSans-Bold.ttf',22); BG=(207,214,223,255); INK=(34,34,51)
    R={b:M.build(b) for b in BODIES}; y0,ch,Z=8,114,4
    for name,kw in (('outfit',dict(sleeve='short',legs='full')),('jacket',dict(sleeve='short',legs='full',jacket=True)),('skirt',dict(sleeve='short',hem='waist',skirt='knee'))):
        Sh=Image.new('RGBA',(120+4*WW*Z,40+4*(ch*Z+8)),BG); d=ImageDraw.Draw(Sh)
        for i,(n,k) in enumerate(VIEWS): d.text((120+i*WW*Z+12,8),n,fill=INK,font=fnt)
        for j,b in enumerate(BODIES):
            d.text((10,40+j*(ch*Z+8)+30),b.capitalize(),fill=INK,font=fnt)
            for i,(n,k) in enumerate(VIEWS):
                im=dress(R[b],k,**kw); im.save(os.path.join(out,'%s_%s_%s.png'%(name,b,k)))
                Sh.alpha_composite(im.crop((0,y0,WW,y0+ch)).resize((WW*Z,ch*Z),Image.NEAREST),(120+i*WW*Z,40+j*(ch*Z+8)))
        Sh.save(os.path.join(out,'%s_all_bodies.png'%name))
    V=[('No sleeves, crop','none','crop','shorts','v'),('Cap, waist','cap','waist','shorts','crew'),('Short, hip','short','hip','knee','v'),('Elbow, hip','elbow','hip','knee','crew'),('Long, long','long','long','full','v'),('Long, hip','long','hip','full','crew')]
    Sh=Image.new('RGBA',(len(V)*WW*3,40+2*(ch*3+8)),BG); d=ImageDraw.Draw(Sh)
    fs=ImageFont.truetype('/usr/share/fonts/truetype/dejavu/DejaVuSans-Bold.ttf',17)
    for i,(n,s,h,l,nk) in enumerate(V):
        d.text((i*WW*3+10,8),n+' · '+l,fill=INK,font=fs)
        for j,k in enumerate(['f','q']):
            im=dress(R['regular'],k,sleeve=s,hem=h,legs=l,neck=nk)
            Sh.alpha_composite(im.crop((0,y0,WW,y0+ch)).resize((WW*3,ch*3),Image.NEAREST),(i*WW*3,40+j*(ch*3+8)))
    Sh.save(os.path.join(out,'outfit_lengths.png')); print('ok')
