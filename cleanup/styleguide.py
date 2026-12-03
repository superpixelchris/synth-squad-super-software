"""The pixel art style guide picture: bad / good pairs for each rule, drawn in the three greys."""
from PIL import Image, ImageDraw, ImageFont
D,M,L=(64,64,64),(144,144,144),(224,224,224)
Z=6; BG=(46,46,64); PANEL=(62,62,84)
try:
    F=ImageFont.truetype('/usr/share/fonts/truetype/dejavu/DejaVuSans-Bold.ttf',15); f=ImageFont.truetype('/usr/share/fonts/truetype/dejavu/DejaVuSans.ttf',13)
except Exception: F=f=ImageFont.load_default()
def torso(shade):           # 16 x 20 shirt-ish block
    g=[[None]*16 for _ in range(20)]
    for y in range(20):
        for x in range(16):
            if (y==0 and (x<2 or x>13)) or (y==19 and (x<1 or x>14)): continue
            edge=x in(0,15) or y in(0,19) or (y==1 and x in(1,14)) or (y==18 and x in(1,14))
            g[y][x]=D if edge else shade(x,y)
    for y,x in ((0,2),(0,13),(19,1),(19,14)):
        g[y][x]=D
    return g
flat=lambda x,y: M if y>=13 else L
form=lambda x,y: M if (x<=4 or (x<=6 and y>=12) or y>=17 or (x>=12 and y<=2 and False)) else L
def pocket(c):
    def s(x,y):
        b=form(x,y)
        if y in(5,8) and 9<=x<=12: return c
        if x in(9,12) and 5<=y<=8: return c
        return b
    return s
def knit(good):
    def s(x,y):
        b=form(x,y)
        if good:
            if x in (4,7,10,13) and 3<=y<=17 and y%3!=0: return M if b==L else D
        else:
            import random; random.seed(x*31+y*7)
            if random.random()<0.12: return D
        return b
    return s
def line(points,w=20,h=12):
    g=[[L]*w for _ in range(h)]
    for x,y in points: g[y][x]=D
    return g
bad_diag=[(0,11),(1,11),(1,10),(2,10),(2,9),(3,9),(4,9),(5,9),(5,8),(6,8),(6,7),(7,7),(8,7),(9,7),(10,7),(10,6),(11,6),(11,5),(12,5),(13,5),(14,5),(15,5),(15,4),(16,4),(16,3),(17,3),(18,2),(19,1)]
good_diag=[]
y=11
for x in range(0,20):
    good_diag.append((x,y))
    if x%2==1: y-=1
good_diag=[(x,y) for x,y in good_diag if y>=0]
def doubled(good):
    def s(x,y):
        b=form(x,y)
        if x==8 and 2<=y<=17: return D if not good else D
        if x==9 and 2<=y<=17: return D if not good else M
        return b
    return s
def draw(img,g,ox,oy):
    d=ImageDraw.Draw(img)
    for y,row in enumerate(g):
        for x,c in enumerate(row):
            if c: d.rectangle([ox+x*Z,oy+y*Z,ox+x*Z+Z-1,oy+y*Z+Z-1],fill=c)
RULES=[
 ('1  Light comes from the upper right','Shade by shape: the side away from the light, under the arms and the chest. Not a flat band across the bottom.',torso(flat),torso(form)),
 ('2  Details in the mid grey','Keep the darkest grey for the outline (and deep shadow). Pockets, seams and buttons use the mid grey.',torso(pocket(D)),torso(pocket(M))),
 ('3  No loose single pixels','A lone pixel reads as dirt at 4K. Patterns are 2–3 pixel clusters that follow the shape (ribs, cables).',torso(knit(False)),torso(knit(True))),
 ('4  Even diagonals','Steps keep one rhythm (1:1, 2:1, 3:1). Curves go from long runs to short ones smoothly.',line(bad_diag),line(good_diag)),
 ('5  One line, not two','Two dark pixels side by side look like a smudge. Use one dark line, or a dark line with a mid-grey edge.',torso(doubled(False)),torso(doubled(True))),
]
W=980; rowh=20*Z+60
img=Image.new('RGB',(W,90+len(RULES)*rowh+70),BG); d=ImageDraw.Draw(img)
d.text((20,16),'Synth Squad pixel art style guide',font=ImageFont.truetype('/usr/share/fonts/truetype/dejavu/DejaVuSans-Bold.ttf',22) if F!=f else F,fill=(255,255,255))
d.text((20,48),'Greys that recolour: dark 64 (outline, deep shadow) · mid 144 (shadow, details) · light 224 (main) · highlight 248 (lit edges, sparingly).',font=f,fill=(200,200,220))
y0=86
for k,(t,desc,bad,good) in enumerate(RULES):
    y=y0+k*rowh; d.rectangle([12,y,W-12,y+rowh-8],fill=PANEL)
    d.text((24,y+8),t,font=F,fill=(255,255,255))
    words=desc.split(); lines=[''];
    for w_ in words:
        if len(lines[-1])+len(w_)>48: lines.append('')
        lines[-1]+=w_+' '
    for i,l in enumerate(lines): d.text((24,y+34+i*18),l,font=f,fill=(210,210,228))
    for j,(g,lab,col) in enumerate(((bad,'✗ messy',(255,110,120)),(good,'✓ clean',(140,210,150)))):
        ox=470+j*250; d.text((ox,y+8),lab,font=F,fill=col)
        draw(img,g,ox,y+32)
d.text((20,img.height-52),'Other rules: a closed 1-pixel dark outline with no gaps · a lit edge (highlight grey 248) on the upper-right of round shapes · patterns bend with the body',font=f,fill=(200,200,220))
d.text((20,img.height-32),'(a plaid narrows at the ankle and breaks at the knee) · the same detail size on every piece (1-pixel buttons, 2-pixel pockets).',font=f,fill=(200,200,220))
img.save('out/styleguide.png'); print(img.size)
