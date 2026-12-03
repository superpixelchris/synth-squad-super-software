from PIL import Image, ImageDraw, ImageFont
W,H=80,128
MAIN=(255,191,165,255); PART=(248,177,147,255); LINE=(239,158,123,255); INNER=(244,168,136,255)
SKIN={(255,191,165),(239,158,123),(248,177,147),(252,178,146),(242,163,129),(244,165,130),(244,168,136)}
L=lambda n: Image.open(n).convert('RGBA')
def shift(im,dx,dy=0):
    o=Image.new('RGBA',(W,H),(0,0,0,0)); o.alpha_composite(im.crop((max(0,-dx),max(0,-dy),W-max(0,dx),H-max(0,dy))),(max(0,dx),max(0,dy))); return o
def cut_cols(im,cols,side,y0=0,y1=H):
    # take whole columns out of rows y0..y1-1: what is beyond them (towards 'side') moves in
    o=im.copy(); p=im.load(); q=o.load(); cols=sorted(cols)
    for y in range(y0,y1):
        row=[p[x,y] for x in range(W) if x not in cols]
        pad=[(0,0,0,0)]*len(cols)
        row = row+pad if side=='R' else pad+row
        for x in range(W): q[x,y]=row[x]
    return o
def skinify(im):
    o=im.copy(); q=o.load()
    for y in range(H):
        for x in range(W):
            c=q[x,y]
            if c[3]>127 and c[:3] not in SKIN: q[x,y]=MAIN
    return o
def clamp_rows(im,y0,y1,a,b):
    o=im.copy(); q=o.load()
    for y in range(y0,y1+1):
        for x in range(W):
            if x<a or x>b: q[x,y]=(0,0,0,0)
    return o
def spans(segs):
    d={}
    for y0,y1,a,b in segs:
        for y in range(y0,y1+1): d[y]=(a,b)
    return d
def blob(sp):
    o=Image.new('RGBA',(W,H),(0,0,0,0)); q=o.load()
    for y,(a,b) in sp.items():
        for x in range(a,b+1): q[x,y]=MAIN
    return o
FOOT_F=spans([(113,113,31,36),(114,114,30,37),(115,116,29,38),(117,117,30,37)])
FOOT_Q=spans([(113,113,31,38),(114,114,30,40),(115,116,30,42),(117,117,30,42)])
mirsp=lambda d,ax=79: {y:(ax-b,ax-a) for y,(a,b) in d.items()}
shsp=lambda d,dx: {y:(a+dx,b+dx) for y,(a,b) in d.items()}
def outline(layers, y_from):
    # layers bottom to top; from row y_from down: a pixel on the figure's outer edge takes the outline colour, an upper layer's edge over a lower one a softer line
    own=[[-1]*W for _ in range(H)]
    for i,im in enumerate(layers):
        p=im.load()
        for y in range(H):
            for x in range(W):
                if p[x,y][3]>127: own[y][x]=i
    out=Image.new('RGBA',(W,H),(0,0,0,0))
    for im in layers: out.alpha_composite(im)
    q=out.load()
    return out,own
def finish(out, own, layers, soft_ids, y_from, LEGS, torso_i):
    q=out.load()
    for y in range(72,78):                      # the torso's lower edge over the hips: one body, no line across it
        for x in range(W):
            if own[y][x]==torso_i and q[x,y][:3] in (LINE[:3],(242,163,129),(244,165,130)) and 0<y+1<H and own[y+1][x]>=0 and own[y+1][x]!=torso_i and x>29 and x<50: q[x,y]=MAIN
    for y in range(y_from,H):
        for x in range(W):
            i=own[y][x]
            if i<0 or i not in soft_ids: continue
            p=layers[i].load(); bg=False; low=False
            for dx,dy in ((1,0),(-1,0),(0,1),(0,-1)):
                X,Y=x+dx,y+dy
                if not(0<=X<W and 0<=Y<H) or own[Y][X]<0: bg=True
                elif own[Y][X]<i and own[Y][X] in soft_ids and i in LEGS and own[Y][X] in LEGS and layers[i].load()[X,Y][3]<=127: low=True
            if bg: q[x,y]=LINE
            elif low: q[x,y]=INNER
            elif q[x,y][:3]==LINE[:3]: q[x,y]=MAIN       # an old outline now inside the figure
    # shade down the right side of the redrawn parts
    for y in range(y_from,H):
        for x in range(W-2):
            i=own[y][x]
            if i in soft_ids and q[x,y][:3]==MAIN[:3] and own[y][x+1]==i and q[x+1,y][:3] in (LINE[:3],INNER[:3]) : q[x,y]=PART
    return out
def view(k, turned, back):
    T=L('torso_%s.png'%k); aL=L('armL_%s.png'%k); aR=L('armR_%s.png'%k); hL=L('handL_%s.png'%k); hR=L('handR_%s.png'%k); hd=L('head_%s.png'%k)
    lL=skinify(L('legL_%s.png'%k)); lR=skinify(L('legR_%s.png'%k)); hp=skinify(L('hips_%s.png'%k))
    lL=clamp_rows(lL,80,94,29,50); lR=clamp_rows(lR,80,94,29,50)
    # a slight waist: a column off each side of the torso, rows 60..69
    def waist(im):
        o=im.copy(); q=o.load()
        for y in range(60,70):
            xs=[x for x in range(W) if q[x,y][3]>127]
            if len(xs)<6: continue
            a,b=xs[0],xs[-1]; q[a+1,y]=q[a,y]; q[a,y]=(0,0,0,0); q[b-1,y]=q[b,y]; q[b,y]=(0,0,0,0)
        return o
    T=waist(T)
    if not turned:
        fL=blob(FOOT_F); fR=blob(mirsp(FOOT_F))
        layers=[lR,lL,fR,fL,hp,T,aL,aR,hL,hR,hd]; soft={0,1,2,3,4}; LEGS={0,1}; ti=5
    else:
        far='L' if back else 'R'            # 3/4 front faces right: the far side is on the right; 3/4 behind is the mirror
        n=3
        if far=='R':
            T=cut_cols(T,[45,46,47],'R'); hp=cut_cols(hp,[43,44,45],'R'); aF=shift(aR,-n); hF=shift(hR,-n); lF=shift(lR,-2); aN,hN,lN=aL,hL,lL
            fN=blob(FOOT_Q); fF=blob(shsp(FOOT_Q,9))
        else:
            T=cut_cols(T,[32,33,34],'L'); hp=cut_cols(hp,[34,35,36],'L'); aF=shift(aL,n); hF=shift(hL,n); lF=shift(lL,2); aN,hN,lN=aR,hR,lR
            fN=blob(mirsp(FOOT_Q)); fF=blob(shsp(mirsp(FOOT_Q),-9))
        layers=[aF,hF,lF,fF,lN,fN,hp,T,aN,hN,hd]; soft={2,3,4,5,6}; LEGS={2,4}; ti=7
    out,own=outline(layers,74)
    return finish(out,own,layers,soft,74,LEGS,ti)
views=[('3/4 front','q',view('q',True,False)),('Front','f',view('f',False,False)),('3/4 behind','qb',view('qb',True,True)),('Behind','b',view('b',False,True))]
Z=6; cw,ch,x0,y0=56,112,12,10
S=Image.new('RGBA',(130+4*cw*Z, 50+2*ch*Z),(207,214,223,255)); d=ImageDraw.Draw(S)
fnt=ImageFont.truetype('/usr/share/fonts/truetype/dejavu/DejaVuSans-Bold.ttf',20)
for k,(n,key,im) in enumerate(views):
    d.text((130+k*cw*Z+10,8),n,fill=(34,34,51),font=fnt)
    S.alpha_composite(L('cur_%s.png'%key).crop((x0,y0,x0+cw,y0+ch)).resize((cw*Z,ch*Z),Image.NEAREST),(130+k*cw*Z,40))
    S.alpha_composite(im.crop((x0,y0,x0+cw,y0+ch)).resize((cw*Z,ch*Z),Image.NEAREST),(130+k*cw*Z,40+ch*Z)); im.save('new_%s.png'%key)
d.text((8,60),'TODAY',fill=(34,34,51),font=fnt); d.text((8,60+ch*Z),'PROPOSED',fill=(34,34,51),font=fnt)
S.save('mannequin_proposal.png'); print('ok')
