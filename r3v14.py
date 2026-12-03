import json, numpy as np, copy
from PIL import Image
L=json.load(open('layout_v14.json')); LAY=L['layout']; DEF=L['defaults']
SH={k:Image.open(f'out_v14/{k}.png').convert('RGBA') for k in LAY}
CAT={}
for key,sh in LAY.items():
    A=np.array(SH[key])[:,:,3]>0
    for s in sh['sections']:
        cats=s['cats'] if s['kind']=='cols' else [s['cat']]
        for ci,cat in enumerate(cats):
            n=s['rows'] if s['kind']=='cols' else s['cols']*s['rows']; lst=[]
            for i in range(n):
                col,row=(ci,i) if s['kind']=='cols' else (i%s['cols'],i//s['cols'])
                cx=s['x']+col*s['cw']; cy=s['y']+row*s['ch']
                sub=A[cy:cy+s['ch'],cx:cx+s['cw']]
                if not sub.any(): lst.append(None); continue
                yy,xx=np.nonzero(sub)
                nm=(s.get('names') or [])[i] if s['kind']=='grid' and i<len(s.get('names') or []) else f'{cat} {i+1}'
                lst.append(dict(n=nm,s=key,r=[cx+int(xx.min()),cy+int(yy.min()),int(xx.max()-xx.min()+1),int(yy.max()-yy.min()+1)],o=[int(xx.min()),int(yy.min())]))
            while lst and lst[-1] is None: lst.pop()
            CAT[cat]=lst
COL={'skin':(250,180,150),'hair':(110,60,37),'top':(217,79,79),'pants':(59,79,138),'acc':(240,240,240),'shoes':(240,240,240)}
def tint(im,col):
    a=np.array(im).astype(float); t=np.array(col,float)
    r,g,b=a[:,:,0],a[:,:,1],a[:,:,2]; lum=0.3*r+0.59*g+0.11*b
    m=(b>r+15)&(b>=g)&(r>80); f=lum/201.6
    for i in range(3): a[:,:,i]=np.where(m,np.clip(t[i]*f,0,255),a[:,:,i])
    return Image.fromarray(a.astype('uint8'))
def render(over={}, head=(24,4), nudge={}, only=None, slots=None):
    slots=copy.deepcopy(slots or DEF['slots']); cv=Image.new('RGBA',(80,128)); boxes={}
    for sl in slots:
        if sl['id'] in over: sl.update(over[sl['id']])
        if only and sl['id'] not in only: continue
        if not sl.get('vis',True): continue
        cat=sl['cat']; a=sl['a']
        if cat=='mouth': cat='mouth_'+sl.get('set','neutral'); a=sl.get('closed',0) if 'frame' not in sl else sl['frame']
        if a is None or a<0 or a>=len(CAT.get(cat,[])) or CAT[cat][a] is None: continue
        A=CAT[cat][a]; x,y,w,h=A['r']; im=SH[A['s']].crop((x,y,x+w,y+h))
        im=tint(im,COL.get(sl.get('link'),(200,200,200))) if sl.get('tint')!='none' else im
        nd=nudge.get(cat,{}).get(str(a),[0,0])
        gx,gy=head if sl['g']=='head' else (0,0)
        if sl.get('pair'):
            ax=gx+sl['axis']; py=gy+sl['y']+A['o'][1]+nd[1]; rx=ax+sl['spread']+A['o'][0]+nd[0]; lx=2*ax-rx-w
            fl=im.transpose(Image.FLIP_LEFT_RIGHT); sw=sl.get('swap')
            cv.alpha_composite(fl if sw else im,(rx,py)); cv.alpha_composite(im if sw else fl,(lx,py)); boxes[sl['id']]=(lx,py,rx+w-lx,h)
        else:
            px=gx+sl['x']+A['o'][0]+nd[0]; py=gy+sl['y']+A['o'][1]+nd[1]; cv.alpha_composite(im,(px,py)); boxes[sl['id']]=(px,py,w,h)
    return cv,boxes
def zoom(cv,crop,z,bg=(40,40,60,255)):
    c=cv.crop(crop); b=Image.new('RGBA',c.size,bg); b.alpha_composite(c); return b.resize((c.width*z,c.height*z),Image.NEAREST)
