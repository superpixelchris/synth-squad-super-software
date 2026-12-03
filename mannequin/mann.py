from PIL import Image, ImageDraw, ImageFont
W,H=80,128
MAIN=(255,191,165,255); PART=(248,177,147,255); LINE=(239,158,123,255); INNER=(244,168,136,255)
def spans(segs):
    d={}
    for y0,y1,a,b in segs:
        for y in range(y0,y1+1): d[y]=(a,b)
    return d
def mir(d): return {y:(79-b,79-a) for y,(a,b) in d.items()}
def shift(d,dx): return {y:(a+dx,b+dx) for y,(a,b) in d.items()}
# ---- front ----
TORSO_F=spans([(42,42,34,45),(43,43,30,49),(44,44,28,51),(45,59,27,52),(60,69,28,51),(70,79,27,52),(80,81,28,51),(82,84,29,50)])
ARM_F=spans([(44,44,24,27),(45,71,23,28),(72,77,24,28)])
LEG_F=spans([(80,94,29,38),(95,99,30,38),(100,105,30,38),(106,108,30,37),(109,113,31,36)])
FOOT_F=spans([(112,112,31,36),(113,113,30,37),(114,116,29,38),(117,117,30,37)])
# ---- 3/4 (facing right; near side on the left) ----
TORSO_Q=spans([(42,42,33,43),(43,43,30,46),(44,44,28,48),(45,59,27,49),(60,69,28,48),(70,79,27,49),(80,81,28,48),(82,84,29,47)])
ARM_QN=spans([(44,44,24,27),(45,71,23,29),(72,77,24,29)])
ARM_QF=spans([(45,45,47,51),(46,71,47,52),(72,77,47,51)])
LEG_QN=spans([(80,94,29,38),(95,99,30,38),(100,105,30,38),(106,108,30,37),(109,113,31,36)])
LEG_QF=spans([(80,94,37,46),(95,105,38,45),(106,108,38,44),(109,113,39,44)])
FOOT_QN=spans([(112,112,31,37),(113,113,30,39),(114,114,30,41),(115,116,30,42),(117,117,30,42)])
FOOT_QF=spans([(112,112,39,45),(113,113,39,47),(114,114,39,49),(115,116,39,50),(117,117,39,50)])
def build(parts, pastes, marks=()):
    # parts: list of (name, spans, wide) bottom to top; pastes: list of (image, dx, zindex)
    own=[[-1]*W for _ in range(H)]; masks=[]
    for i,(n,sp,wide) in enumerate(parts):
        m=[[False]*W for _ in range(H)]
        for y,(a,b) in sp.items():
            for x in range(a,b+1):
                if 0<=x<W and 0<=y<H: m[y][x]=True; own[y][x]=i
        masks.append(m)
    im=Image.new('RGBA',(W,H),(0,0,0,0)); px=im.load()
    inm=lambda i,x,y: 0<=x<W and 0<=y<H and masks[i][y][x]
    for y in range(H):
        for x in range(W):
            i=own[y][x]
            if i<0: continue
            wide=parts[i][2]; edge=False; bg=False
            for dx,dy in ((1,0),(-1,0),(0,1),(0,-1)):
                X,Y=x+dx,y+dy
                if not inm(i,X,Y):
                    edge=True
                    if not (0<=X<W and 0<=Y<H) or own[Y][X]<0: bg=True
            if edge:
                # this part's own edge: on the background the outline; over another part a softer line (only where this part is on top)
                low=any(0<=x+dx<W and 0<=y+dy<H and own[y+dy][x+dx]>=0 and own[y+dy][x+dx]<i and not inm(i,x+dx,y+dy) for dx,dy in ((1,0),(-1,0),(0,1),(0,-1)))
                px[x,y]=LINE if bg else (INNER if low else MAIN)
            else:
                sh=False
                for k in range(1,(2 if wide else 1)+1):
                    if not inm(i,x+k+1,y) and inm(i,x+k,y): sh=True
                px[x,y]=PART if sh else MAIN
    for (x,y0,y1) in marks:
        for y in range(y0,y1+1):
            if px[x,y][3]: px[x,y]=INNER
    return im, own
def compose(parts_under, pastes_under, parts_over, pastes_over, marks=()):
    # far things first, then the body, then pasted head and near hand
    base=Image.new('RGBA',(W,H),(0,0,0,0))
    im,_=build(parts_under+parts_over, [], marks)
    out=Image.new('RGBA',(W,H),(0,0,0,0))
    for p,dx in pastes_under: out.alpha_composite(p,(dx,0)) if dx>=0 else out.alpha_composite(p.crop((-dx,0,W,H)),(0,0))
    out.alpha_composite(im)
    for p,dx in pastes_over: out.alpha_composite(p,(dx,0)) if dx>=0 else out.alpha_composite(p.crop((-dx,0,W,H)),(0,0))
    return out
L=lambda n: Image.open(n).convert('RGBA')
def front(back=False):
    k='b' if back else 'f'
    parts=[('legL',LEG_F,False),('legR',mir(LEG_F),False),('footL',FOOT_F,False),('footR',mir(FOOT_F),False),('torso',TORSO_F,True),('armL',ARM_F,False),('armR',mir(ARM_F),False)]
    marks=[(39,81,84),(40,81,84)] if back else []
    return compose([],[],parts,[(L('handL_%s.png'%k),0),(L('handR_%s.png'%k),0),(L('head_%s.png'%k),0)],marks)
def quarter(back=False):
    f=(lambda d: mir(d)) if back else (lambda d: d); k='qb' if back else 'q'
    under=[('armF',f(ARM_QF),False),('legF',f(LEG_QF),False),('footF',f(FOOT_QF),False)]
    over=[('legN',f(LEG_QN),False),('footN',f(FOOT_QN),False),('torso',f(TORSO_Q),True),('armN',f(ARM_QN),False)]
    nearH,farH=('handR','handL') if back else ('handL','handR')
    return compose(under,[(L('%s_%s.png'%(farH,k)),(1 if back else -1))],over,[(L('%s_%s.png'%(nearH,k)),(2 if back else 0)),(L('head_%s.png'%k),0)])
views=[('3/4 front','q',quarter()),('Front','f',front()),('3/4 behind','qb',quarter(True)),('Behind','b',front(True))]
Z=6; cw,ch,x0,y0=56,112,12,10
S=Image.new('RGBA',(120+4*cw*Z, 50+2*ch*Z),(207,214,223,255)); d=ImageDraw.Draw(S)
try: fnt=ImageFont.truetype('/usr/share/fonts/truetype/dejavu/DejaVuSans-Bold.ttf',20)
except: fnt=ImageFont.load_default()
for k,(n,key,im) in enumerate(views):
    d.text((120+k*cw*Z+10,8),n,fill=(34,34,51),font=fnt)
    cur=L('cur_%s.png'%key).crop((x0,y0,x0+cw,y0+ch)).resize((cw*Z,ch*Z),Image.NEAREST); S.alpha_composite(cur,(120+k*cw*Z,40))
    new=im.crop((x0,y0,x0+cw,y0+ch)).resize((cw*Z,ch*Z),Image.NEAREST); S.alpha_composite(new,(120+k*cw*Z,40+ch*Z)); im.save('new_%s.png'%key)
d.text((8,60),'TODAY',fill=(34,34,51),font=fnt); d.text((8,60+ch*Z),'PROPOSED',fill=(34,34,51),font=fnt)
S.save('mannequin_proposal.png'); print('ok')
