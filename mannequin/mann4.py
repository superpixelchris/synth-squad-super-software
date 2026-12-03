from PIL import Image, ImageDraw, ImageFont
W,H=80,128; WW=128; OX=24
MAIN=(255,191,165,255); PART=(248,177,147,255); LINE=(239,158,123,255); INNER=(244,168,136,255)
SKIN={(255,191,165),(239,158,123),(248,177,147),(252,178,146),(242,163,129),(244,165,130),(244,168,136)}
L=lambda n: Image.open(n).convert('RGBA')
def wide(im,dx=0):
    o=Image.new('RGBA',(WW,H),(0,0,0,0)); o.alpha_composite(im,(OX+dx,0)) if OX+dx>=0 else None; return o
def mirror(im): return im.transpose(Image.FLIP_LEFT_RIGHT)          # about the middle of the wide sheet (x 63.5 = the body's 39.5)
def shiftw(im,dx):
    o=Image.new('RGBA',(WW,H),(0,0,0,0)); o.alpha_composite(im.crop((max(0,-dx),0,WW-max(0,dx),H)),(max(0,dx),0)); return o
def cut_cols(im,cols,side,y0=0,y1=H):
    o=im.copy(); p=im.load(); q=o.load(); n=im.width
    for y in range(y0,y1):
        row=[p[x,y] for x in range(n) if x not in cols]; pad=[(0,0,0,0)]*(n-len(row))
        row = row+pad if side=='R' else pad+row
        for x in range(n): q[x,y]=row[x]
    return o
def skinify(im):
    o=im.copy(); q=o.load()
    for y in range(H):
        for x in range(im.width):
            c=q[x,y]
            if c[3]>127 and c[:3] not in SKIN: q[x,y]=MAIN
    return o
def clamp_rows(im,y0,y1,a,b):
    o=im.copy(); q=o.load()
    for y in range(y0,y1+1):
        for x in range(im.width):
            if x<a or x>b: q[x,y]=(0,0,0,0)
    return o
def waist(im):
    o=im.copy(); q=o.load()
    for y in range(60,70):
        xs=[x for x in range(im.width) if q[x,y][3]>127]
        if len(xs)<6: continue
        a,b=xs[0],xs[-1]; q[a+1,y]=q[a,y]; q[a,y]=(0,0,0,0); q[b-1,y]=q[b,y]; q[b,y]=(0,0,0,0)
    return o
def shorten(arm, n):
    # a hanging arm made shorter for a turned view: whole rows taken out where the row is the same as the one above (plain arm, never a line or the hand)
    p=arm.load(); rows=[[p[x,y] for x in range(W)] for y in range(H)]
    y=74; out=0; kill=set()
    while y>48 and out<n:
        if rows[y]==rows[y-1] and (y+1) not in kill: kill.add(y); out+=1; y-=2
        else: y-=1
    keep=[r for i,r in enumerate(rows) if i not in kill]
    top=[[(0,0,0,0)]*W for _ in range(len(kill))]
    # rows above the arm stay put: the part below the cut moves up
    first=min(kill) if kill else 0
    new=rows[:first]+[r for i,r in enumerate(rows) if i>=first and i not in kill]+top
    o=Image.new('RGBA',(W,H),(0,0,0,0)); q=o.load()
    for yy in range(H):
        for x in range(W): q[x,yy]=new[yy][x]
    return o, len(kill)
def rot_left(arm, px, py):
    # a hanging arm (in the 80-wide body's coordinates) turned to point left from its shoulder joint, on the wide sheet
    o=Image.new('RGBA',(WW,H),(0,0,0,0)); q=o.load(); p=arm.load()
    for y in range(H):
        for x in range(W):
            c=p[x,y]
            if c[3]<=127: continue
            X=px-(y-py)+OX; Y=py+(x-px)
            if 0<=X<WW and 0<=Y<H: q[X,Y]=c
    return o
def spans(segs):
    d={}
    for y0,y1,a,b in segs:
        for y in range(y0,y1+1): d[y]=(a,b)
    return d
def blob(sp):
    o=Image.new('RGBA',(WW,H),(0,0,0,0)); q=o.load()
    for y,(a,b) in sp.items():
        for x in range(a+OX,b+OX+1): q[x,y]=MAIN
    return o
FOOT_F=spans([(113,113,31,36),(114,114,30,37),(115,116,29,38),(117,117,30,37)])
FOOT_Q=spans([(113,113,31,38),(114,114,30,40),(115,116,30,42),(117,117,30,42)])
mirsp=lambda d: {y:(79-b,79-a) for y,(a,b) in d.items()}
shsp=lambda d,dx: {y:(a+dx,b+dx) for y,(a,b) in d.items()}
def compose(layers, soft, LEGS, keep_top):
    own=[[-1]*WW for _ in range(H)]
    for i,im in enumerate(layers):
        p=im.load()
        for y in range(H):
            for x in range(WW):
                if p[x,y][3]>127: own[y][x]=i
    out=Image.new('RGBA',(WW,H),(0,0,0,0))
    for im in layers: out.alpha_composite(im)
    q=out.load(); src=[im.load() for im in layers]
    for y in range(H):
        for x in range(WW):
            i=own[y][x]
            if i<0 or i not in soft: continue
            bg=False; low=False; seam=False
            for dx,dy in ((1,0),(-1,0),(0,1),(0,-1)):
                X,Y=x+dx,y+dy
                if not(0<=X<WW and 0<=Y<H) or own[Y][X]<0: bg=True
                elif own[Y][X]!=i:
                    seam=True
                    if own[Y][X]<i and i in LEGS and own[Y][X] in LEGS and src[i][X,Y][3]<=127: low=True
            if bg: q[x,y]=LINE
            elif low: q[x,y]=INNER
            elif seam and q[x,y][:3] in (LINE[:3],(242,163,129),(244,165,130)): q[x,y]=MAIN       # one body: no line where two of its pieces meet
    # the new plain parts (pelvis, feet): shaded down their right side like the rest
    for y in range(74,H):
        for x in range(WW-2):
            i=own[y][x]
            if i in keep_top and q[x,y][:3]==MAIN[:3] and own[y][x+1]==i and q[x+1,y][:3]==LINE[:3]: q[x,y]=PART
    return out
def tarm(px,py):
    # the left arm in a T-pose: the hanging upper arm and forearm turned out from the shoulder, and a plain mitt hand on the end (no fingers)
    a=rot_left(L('armL_f.png'),px,py); q=a.load(); x0=px-38+OX; c=py
    rows={-4:(3,7),-3:(1,8),-2:(0,8),-1:(0,8),0:(0,8),1:(0,8),2:(0,8),3:(1,8),4:(3,7)}
    for dy,(u,v) in rows.items():
        for dx in range(u,v+1): q[x0+dx,c+dy]=PART if dy==3 or (dy==2 and dx in (0,)) else MAIN
    return a
def view(k, turned, back):
    T=waist(L('torso_%s.png'%k)); hd=L('head_%s.png'%k)
    lL=clamp_rows(skinify(L('legL_%s.png'%k)),80,94,29,50); lR=clamp_rows(skinify(L('legR_%s.png'%k)),80,94,29,50); hp=skinify(L('hips_%s.png'%k))
    PX,PY=26,47; aLeft=tarm(PX,PY)
    if not turned:
        aL=aLeft; aR=mirror(aL)
        fL=blob(FOOT_F); fR=blob(mirsp(FOOT_F))
        layers=[wide(lR),wide(lL),fR,fL,wide(hp),wide(T),aL,aR,wide(hd)]; soft={0,1,2,3,4,5,6,7}; LEGS={0,1}; plain={2,3,4}
    else:
        S=2                                        # the turned body keeps its place under the neck, as the 3/4 drawing has it
        if not back:                               # facing right: the near side is the left, the far side the right
            T=cut_cols(T,[45,46,47],'R'); hp=cut_cols(hp,[43,44,45],'R')
            aN=shiftw(aLeft,S); aF=shiftw(mirror(aLeft),-3+S); lN,lF=wide(lL,S),wide(lR,-2+S); fN=shiftw(blob(FOOT_Q),S); fF=shiftw(blob(shsp(FOOT_Q,9)),S); bx=S
        else:
            T=cut_cols(T,[32,33,34],'L'); hp=cut_cols(hp,[34,35,36],'L')
            aN=shiftw(mirror(aLeft),-S); aF=shiftw(aLeft,3-S); lN,lF=wide(lR,-S),wide(lL,2-S); fN=shiftw(blob(mirsp(FOOT_Q)),-S); fF=shiftw(blob(shsp(mirsp(FOOT_Q),-9)),-S); bx=-S
        layers=[aF,lF,fF,lN,fN,wide(hp,bx),wide(T,bx),aN,wide(hd)]; soft={0,1,2,3,4,5,6,7}; LEGS={1,3}; plain={2,4,5}
    out=compose(layers,soft,LEGS,plain)
    q=out.load()
    if not back:                                   # a navel, so the bare body reads as a body
        cx=63 if not turned else 64
        if q[cx,69][:3]==MAIN[:3]: q[cx,69]=PART
    return out
views=[('3/4 front',view('q',True,False)),('Front',view('f',False,False)),('3/4 behind',view('qb',True,True)),('Behind',view('b',False,True))]
Z=5; y0,ch=8,114
S=Image.new('RGBA',(2*WW*Z+20, 2*(ch*Z+40)+10),(207,214,223,255)); d=ImageDraw.Draw(S)
fnt=ImageFont.truetype('/usr/share/fonts/truetype/dejavu/DejaVuSans-Bold.ttf',22)
for k,(n,im) in enumerate(views):
    ox=10+(k%2)*WW*Z; oy=10+(k//2)*(ch*Z+40)
    d.text((ox+8,oy),n,fill=(34,34,51),font=fnt)
    S.alpha_composite(im.crop((0,y0,WW,y0+ch)).resize((WW*Z,ch*Z),Image.NEAREST),(ox,oy+30)); im.save('tpose_%d.png'%k)
S.save('mannequin_tpose.png'); print('ok')
