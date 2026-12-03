import sys; sys.path.insert(0,'/home/claude/rig/chars'); from prep3 import *
from PIL import Image, ImageDraw
def sheet(ch, specs, out, S=6):
    ims=[]
    for view, name, inside in specs:
        a,x,y=ch.layer(view,name,inside); a,x,y=trim(a,x,y); ims.append((f'{name} @{x},{y} {a.shape[1]}x{a.shape[0]}', a))
    W=sum(a.shape[1]*S+12 for _,a in ims)+12; H=max(a.shape[0] for _,a in ims)*S+30
    c=Image.new('RGBA',(W,H),(84,88,104,255)); d=ImageDraw.Draw(c); x=12
    for lab,a in ims:
        im=Image.fromarray(a).resize((a.shape[1]*S,a.shape[0]*S),0); c.alpha_composite(im,(x,4)); d.text((x,H-22),lab[:34],fill=(255,255,255)); x+=a.shape[1]*S+12
    c.save(out)
if __name__=='__main__':
    R=Char('roddy'); BS='Body side'; SV='Side view'
    sheet(R,[(BS,'suirtjacket','jacket'),(BS,'pink shirt','shirt'),(BS,'torso',None),(BS,'TopArm suit','+toparm_front'),(BS,'bottomarmsuit','+bottomarm_front'),(BS,'hipssuit','Hips')],'pk_r1.png')
    sheet(R,[(BS,'toplegsuit','+leg_front'),(BS,'suitbottomleg','+leg_front'),(BS,'hipsdenim','Hips'),(BS,'toplegdenim','+leg_front'),(BS,'bottomlegdenim','+leg_front'),(BS,'white shirt','shirt'),(BS,'Music_Shed_overalls','jacket')],'pk_r2.png')
    sheet(R,[(SV,'roddyoldblemishes','blemishes'),(SV,'Roddy_head old','+headshape'),(SV,'Roddy hair back','+headshape'),(SV,'roddy_Master_stubble','+Beard')],'pk_r3.png',S=8)
