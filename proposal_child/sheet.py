# /home/claude/child_bodies_proposal.png (stage 5a). Bare bodies from the generator; head, hair and hats are the tool's own drawings (heads/).
import sys; sys.dont_write_bytecode=True
import numpy as np
from PIL import Image, ImageDraw, ImageFont
import comp as C
M,LMK,OX=C.M,C.LMK,C.OX
BG=(207,214,223,255); INK=(34,34,51); RED=(196,60,60); BLU=(70,90,130); GREY=(110,120,135)
F=lambda s:ImageFont.truetype('/usr/share/fonts/truetype/dejavu/DejaVuSans.ttf',s); FB=lambda s:ImageFont.truetype('/usr/share/fonts/truetype/dejavu/DejaVuSans-Bold.ttf',s)
Z=5; HEADROWS=27                                   # (one head = 27 rows, as in the first proposal: 105 rows = 3.9 heads)
def cell(im,x0,x1,y0,y1): return im.crop((OX+x0,y0,OX+x1,y1)).resize(((x1-x0)*Z,(y1-y0)*Z),Image.NEAREST)
def span(p,art=None):
    U=np.zeros((C.H,C.WW),bool)
    for m in p.values(): U|=m
    xs=np.where(U.any(0))[0]; return int(xs[-1]-xs[0]+1)
COLS=[('Adult, regular','regular','regular','as it is now'),('Adult, short','regular','short','as it is now'),('Teen','thin','short','= short + thin, no new art'),
      ('Child (about 7 to 10)','regular','child','NEW: its own drawn body'),('Small child (about 3 to 5)','regular','small','NEW: its own drawn body')]
GUIDES=[('shoulder','shoulder'),('waist','waist'),('hip','hip'),('knee','knee'),('ankle','ankle')]
W=2320; x0,x1,y0,y1=12,68,8,120; cw=(x1-x0)*Z; ch=(y1-y0)*Z; colW=(W-40)//5
top=150; rowH=ch+84
secB=top+2*rowH+20; hy0,hy1=30,120; hch=(hy1-hy0)*Z; hrow=hch+34; LOOKS4=[('Sophia_long','Sophia long (hair, with back hair)'),('Cap','Cap over Crew hair'),('Hijab','Hijab')]; LOOKS2=[('Afro','Afro'),('Ponytail','Ponytail'),('Beanie','Beanie over Bob hair')]
secC=secB+70+3*hrow+10; secD=secC+50+hrow+10; secE=secD+50+hrow+10; Htot=secE+34+2*hrow+30
S=Image.new('RGBA',(W,Htot),BG); d=ImageDraw.Draw(S)
d.text((20,14),"Children's bodies, stage 1: the bare shapes (no clothes yet)",fill=INK,font=FB(30))
d.text((20,56),'Shown 5x. Feet stand on row 117 in every size. The head is the adult drawing, unchanged, in every size; one head = 27 rows.',fill=INK,font=F(16))
d.text((20,78),'Child and small child are bodies drawn by rule on their own tables (longer trunk on shorter legs, no waist, narrow shoulders, short neck, limbs that hardly taper, small hands and feet),',fill=INK,font=F(16))
d.text((20,100),'not the adult with rows cut out. Red lines: shoulder, waist, hip, knee, ankle with their pixel row; blue: head top. Under each: height in rows and heads, width across the hands, leg share of the body.',fill=INK,font=F(16))
info={}
for r,(view,vn) in enumerate((('f','Front'),('q','3/4'))):
    for i,(name,body,h,sub) in enumerate(COLS):
        ox=24+i*colW; oy=top+r*rowH; im,p=C.figure(body,h,view); lm=p.lm
        d.text((ox,oy),'%s · %s'%(name,vn),fill=INK,font=FB(16)); d.text((ox,oy+20),sub,fill=RED if 'NEW' in sub else GREY,font=F(13))
        S.alpha_composite(cell(im,x0,x1,y0,y1),(ox,oy+42))
        for gn,key in GUIDES:
            Y=oy+42+(getattr(lm,key)-y0)*Z+Z//2
            d.line((ox,Y,ox+cw+8,Y),fill=RED+(255,),width=1); d.text((ox+cw+12,Y-8),'%s %d'%(gn,getattr(lm,key)),fill=RED,font=F(13))
        Y=oy+42+(lm.head_top-y0)*Z; d.line((ox,Y,ox+cw+8,Y),fill=BLU+(255,)); d.text((ox+cw+12,Y-8),'head top %d'%lm.head_top,fill=BLU,font=F(13))
        rows=lm.floor-lm.head_top+1; legs=lm.floor-lm.crotch; body_rows=lm.floor-(lm.head_top+HEADROWS-1)
        info[(name,view)]=(rows,span(p),legs,body_rows)
        d.text((ox,oy+42+ch+2),'%d rows · %.1f heads · %d px across the hands · legs %d of %d body rows (%d%%)'%(rows,rows/HEADROWS,span(p),legs,body_rows,round(100*legs/body_rows)),fill=INK,font=F(12))
# ---- B: all four views with three hair / hat items
d.line((20,secB-6,W-20,secB-6),fill=INK+(255,))
d.text((20,secB),'Head attachment: child and small child in all four views, with hair and hats from the catalogue',fill=INK,font=FB(22))
d.text((20,secB+30),'Head, hair and hats are the tool\'s own pieces, moved down whole (child 25 rows, small child 43) and laid over or behind the body exactly as on an adult. Nothing is redrawn or resized.',fill=INK,font=F(15))
VIEWS=[('f','front'),('q','3/4'),('qb','3/4 behind'),('b','behind')]; hx0,hx1=10,70; fw=(hx1-hx0)*Z-22
def strip(oy,figs):
    for i,(lab,im) in enumerate(figs):
        ox=24+i*((W-48)//8); S.alpha_composite(cell(im,hx0,hx1,hy0,hy1),(ox,oy+20)); d.text((ox+4,oy),lab,fill=INK,font=F(13))
for j,(look,ln) in enumerate(LOOKS4):
    strip(secB+70+j*hrow,[('%s · %s · %s'%(ln.split(' (')[0] if s=='small' else ln.split(' (')[0],'child' if s=='child' else 'small child',vn),C.figure('regular',s,v,look)[0]) for s in ('child','small') for v,vn in VIEWS])
d.text((20,secC),'Three more items, front and 3/4 (six items in all)',fill=INK,font=FB(18))
figs=[('%s · %s · %s'%(ln,'child' if s=='child' else 'small child',vn),C.figure('regular',s,v,look)[0]) for look,ln in LOOKS2[:2] for s in ('child','small') for v,vn in VIEWS[:2]]
strip(secC+30,figs)
d.text((20,secD),'Beanie (sixth item); and the thin build, bare, front and 3/4',fill=INK,font=FB(18))
figs=[('%s · %s · %s'%('Beanie','child' if s=='child' else 'small child',vn),C.figure('regular',s,v,'Beanie')[0]) for s in ('child','small') for v,vn in VIEWS[:2]]
figs+=[('thin build · %s · %s'%('child' if s=='child' else 'small child',vn),C.figure('thin',s,v)[0]) for s in ('child','small') for v,vn in VIEWS[:2]]
strip(secD+30,figs)
# ---- E: bare in four views + posed
d.line((20,secE-6,W-20,secE-6),fill=INK+(255,))
d.text((20,secE),'Bare in all four views, and posed: the parts turned on their own joints (arms up; walk; sit; deep bend). Every joint is a round disc centred on its pivot.',fill=INK,font=FB(18))
POSES=[('arms up','f',{'armL':(155,15),'armR':(-155,-15)}),('walk','q',{'legL':(-28,18),'legR':(22,24),'armL':(24,-18),'armR':(-22,-24)}),
       ('sit','q',{'legL':(-88,88),'legR':(-84,86),'armL':(-20,-40),'armR':(-16,-36)}),('deep bend','q',{'legL':(-118,135),'legR':(-112,132),'armL':(-60,-30),'armR':(-52,-30)})]
figs=[]
for s in ('child','small'):
    figs+=[('%s · bare · %s'%('child' if s=='child' else 'small child',vn),C.figure('regular',s,v)[0]) for v,vn in VIEWS]
strip(secE+34,figs)
oy=secE+34+hrow; figs=[]
for s in ('child','small'):
    figs+=[('%s · %s'%('child' if s=='child' else 'small child',pn),C.figure('regular',s,v,'bald',ang)[0]) for pn,v,ang in POSES]
strip(oy,figs)
S.convert('RGB').save('/home/claude/child_bodies_proposal.png'); print(S.size)
for k,v in info.items(): print(k,v)
