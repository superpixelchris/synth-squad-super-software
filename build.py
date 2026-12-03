import numpy as np, json
from PIL import Image
from scipy import ndimage
SHEETS=['accessories','bottoms','hair','mouths','skin','tops']
A={s:np.array(Image.open(s+'.png').convert('RGBA'))[:,:,3]>0 for s in SHEETS}
LAB={}
for s in SHEETS:
    lab,n=ndimage.label(A[s],structure=np.ones((3,3)))
    objs=ndimage.find_objects(lab)
    cs=[]
    for i,sl in enumerate(objs):
        m=lab[sl]==i+1; yy,xx=np.nonzero(m)
        cs.append(dict(i=i+1,x=sl[1].start,y=sl[0].start,w=sl[1].stop-sl[1].start,h=sl[0].stop-sl[0].start,cx=sl[1].start+xx.mean(),cy=sl[0].start+yy.mean()))
    LAB[s]=(lab,cs)

def union(cs):
    x0=min(c['x'] for c in cs); y0=min(c['y'] for c in cs)
    x1=max(c['x']+c['w'] for c in cs); y1=max(c['y']+c['h'] for c in cs)
    return [int(x0),int(y0),int(x1-x0),int(y1-y0)]
def incell(s,x,y,w,h):
    return [c for c in LAB[s][1] if x<=c['cx']<x+w and y<=c['cy']<y+h]
def bleed(s,r,cs):
    lab=LAB[s][0]; ids=set(c['i'] for c in cs)
    sub=lab[r[1]:r[1]+r[3], r[0]:r[0]+r[2]]
    return int(((sub>0)&~np.isin(sub,list(ids))).sum())

CAT={}
def add(cat,name,s,cell,anchor='frame',cells=None):
    """cell=(x,y,w,h) region; anchor 'frame' => offset relative to cell origin;
       'top'/'bottom'/'center' => bbox based (x centered); 'rowc' => x centred, y relative to cell top"""
    cs=incell(s,*cell)
    if not cs: return
    r=union(cs); b=bleed(s,r,cs)
    if b: print('BLEED',cat,name,b)
    x,y,w,h=r
    if anchor=='frame': o=[x-cell[0], y-cell[1]]
    elif anchor=='top': o=[-(w//2),0]
    elif anchor=='bottom': o=[-(w//2),-h]
    elif anchor=='center': o=[-(w//2),-(h//2)]
    elif anchor=='rowc': o=[-(w//2), y-cell[1]]
    CAT.setdefault(cat,[]).append(dict(n=name,s=s,r=r,o=o))

# ---------- HAIR sheet (48 grid) ----------
for row in range(5):
    for col in range(7):
        add('hair',f'Hair {"ABCDE"[row]}{col+1}','hair',(col*48,row*48,48,48))
for st,row in (('Thick',5),('Thin',6)):
    for i,e in enumerate(['angry','worried','neutral','skeptical']):
        add('brows',f'{st} {e}','hair',(i*48,row*48,48,48))
for row in range(8): add('mustache',f'Mustache {row+1}','hair',(384,row*48,48,48))
for row in range(10): add('beard',f'Beard {row+1}','hair',(432,row*48,48,48))
# ---------- SKIN ----------
for i in range(8): add('head',f'Head {i+1}','skin',(i*32,0,32,32))
add('head','Head 9','skin',(0,32,32,32))
CAT['whites']=[dict(n='Eye whites',s='skin',r=[2,100,13,5],o=[2,4])]
CAT['pupils']=[dict(n='Pupils',s='skin',r=[4,87,8,3],o=[4,5])]
lids=['Open','Upper lid','Squint','Squint 2','Squint 3','Narrow','Wide open','Closed']
for i,y in enumerate([48,64,80,96,112,128,160,176]):
    add('lids',lids[i],'skin',(190,y,22,16))
for i,y in enumerate(range(32,208,16)): add('nose',f'Nose {i+1}','skin',(96,y,16,16))
k=1
for y in range(32,224,16):
    if incell('skin',64,y,16,16): add('feature',f'Face mark {k}','skin',(64,y,16,16)); k+=1
add('feature',f'Face mark {k}','skin',(48,88,8,8))
k=1
for (x,y) in [(16,128),(16,144),(16,160),(16,176),(32,128),(32,144),(32,160)]:
    add('tattoo',f'Tattoo {k}','skin',(x,y,16,16),'center'); k+=1
k=1
for y in (128,160):
    for x in (128,144,160,176): add('hand',f'Hand {k}','skin',(x,y,16,32),'top'); k+=1
for i,x in enumerate((208,224,240)):
    add('uarm',['Thin','Medium','Thick'][i]+' upper arm','skin',(x,48,16,24),'top')
    add('larm',['Thin','Medium','Thick'][i]+' lower arm','skin',(x,72,16,24),'top')
add('ear','Ear','skin',(240,100,16,20),'center')
add('neck','Neck','skin',(160,50,16,15),'top')
add('collar','Collarbone','skin',(156,65,24,12),'top')
# ---------- TOPS ----------
k=1
for col in range(3):
    for row in range(5):
        add('top',f'Top {"ABC"[col]}{row+1}','tops',(col*48,row*48,48,48),'top')
add('top','Tank top D1','tops',(144,0,48,50),'top'); add('top','Tank top D2','tops',(144,50,48,50),'top')
add('hood','Hood','tops',(144,100,48,48),'top')
for i,y in enumerate((0,32)): add('usleeve',f'Upper sleeve {i+1}','tops',(196,y,20,32),'top')
for i,y in enumerate((64,96,128,160,192)): add('lsleeve',f'Lower sleeve {i+1}','tops',(196,y,20,32),'top')
# ---------- BOTTOMS ----------
for b,(y0,cols) in enumerate([(0,[0,32,64,96,128]),(95,[0,32,64,96])]):
    for j,x in enumerate(cols):
        n=b*5+j+1
        add('hips',f'Trousers {n} hips','bottoms',(x,y0,32,16),'top')
        add('thighs',f'Trousers {n} thighs','bottoms',(x,y0+16,32,24),'top')
        add('calves',f'Trousers {n} calves','bottoms',(x,y0+40,32,24),'top')
k=1
for x in (0,40):
    for y in range(176,256,15):
        cs=incell('bottoms',x,y,40,15)
        if cs: add('shoe',f'Shoe {k}','bottoms',(x,y,40,15),'bottom'); k+=1
add('skirt','Long skirt','bottoms',(76,176,38,50),'top')
add('skirt','Midi skirt','bottoms',(114,176,30,40),'top')
add('skirt','Short skirt','bottoms',(144,176,40,30),'top')
# ---------- MOUTHS (16 grid) ----------
for row in range(15): add('mouthOne',f'Expression {row+1}','mouths',(0,row*16,16,16))
for ci,set_ in ((1,'neutral'),(2,'happy'),(3,'sad')):
    for row in range(2,14): add('mouth_'+set_,f'{set_} {row-1}','mouths',(ci*16,row*16,16,16))
# ---------- ACCESSORIES (32 rows, x-centred) ----------
add('nosering','Nose ring','accessories',(0,0,40,32),'rowc')
for i,y in enumerate(range(32,256,32)): add('glasses',f'Glasses {i+1}','accessories',(0,y,40,32),'rowc')
for i,y in enumerate(range(0,256,32)): add('hat',f'Headwear {i+1}','accessories',(40,y,50,32),'rowc')
add('hat','Headscarf','accessories',(96,0,38,60),'rowc')
add('hat','Headband','accessories',(96,64,38,32),'rowc')
k=1
for y in range(96,256,32): add('neckwear',f'Neckwear {k}','accessories',(96,y,38,32),'rowc'); k+=1
for y in range(0,256,32):
    if incell('accessories',134,y,26,32): add('neckwear',f'Neckwear {k}','accessories',(134,y,26,32),'rowc'); k+=1
add('neckwear',f'Neckwear {k}','accessories',(160,0,40,60),'rowc')
for c,v in CAT.items(): print(c,len(v))
json.dump(CAT,open('catalog.json','w'))
