import json, sys
import numpy as np
from PIL import Image
CAT=json.load(open('catalog.json')); RIG=json.load(open('rig.json'))
SH={s:Image.open(s+'.png').convert('RGBA') for s in ['accessories','bottoms','hair','mouths','skin','tops']}
REF=np.array([192,203,220],float)
BLUE={'skin','hair','tops','mouths'}
def tint(im,col,mode,sheet):
    if mode=='none': return im
    a=np.array(im).astype(float); t=np.array([int(col[i:i+2],16) for i in (1,3,5)],float)
    r,g,b=a[:,:,0],a[:,:,1],a[:,:,2]
    if sheet in BLUE:
        m=(b>r+15)&(b>=g)&(r>80); f=(0.3*r+0.59*g+0.11*b)/(0.3*192+0.59*203+0.11*220)
    else:
        m=(abs(r-g)<6)&(abs(g-b)<6)&(r>=150); f=r/227
    for i in range(3): a[:,:,i]=np.where(m,np.clip(t[i]*f,0,255),a[:,:,i])
    return Image.fromarray(a.astype('uint8'))
def render(rig,over={}):
    W,H=rig['w'],rig['h']; cv=Image.new('RGBA',(W,H),(0,0,0,0))
    hx,hy=rig['head']
    for sl in rig['slots']:
        a=over.get(sl['id'],sl['a'])
        if a is None or a<0 or not sl.get('vis',True): continue
        cat=sl['cat']; asset=CAT[cat][a]
        x,y,w,h=asset['r']; im=tint(SH[asset['s']].crop((x,y,x+w,y+h)),sl.get('color','#c0cbdc'),sl.get('tint','smart'),asset['s'])
        ox,oy=asset['o']; nd=rig.get('nudge',{}).get(cat,{}).get(str(a),[0,0]); ox+=nd[0]; oy+=nd[1]; gx,gy=(hx,hy) if sl['g']=='head' else (0,0)
        if sl.get('pair'):
            ax=gx+sl['axis']; py=gy+sl['y']+oy
            rx=ax+sl['spread']
            cv.alpha_composite(im,(rx,py))
            cv.alpha_composite(im.transpose(Image.FLIP_LEFT_RIGHT),(2*ax-rx-w,py))
        else:
            cv.alpha_composite(im,(gx+sl['x']+ox,gy+sl['y']+oy))
    return cv
if __name__=='__main__':
    z=int(sys.argv[1]) if len(sys.argv)>1 else 5
    cv=render(RIG); bg=Image.new('RGBA',cv.size,(40,40,60,255)); bg.alpha_composite(cv)
    bg.resize((cv.width*z,cv.height*z),Image.NEAREST).save('preview.png')
