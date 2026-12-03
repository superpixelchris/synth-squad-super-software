from r3 import *
import sys
SHIFT={'whites':(-3,0),'pupils':(-3,0),'lids':(-3,0),'brows':(-4,0),'nose':(-3,0),'mustache':(-4,0),'beard':(-3,0),'glasses':(-4,0),'hat':(-2,0),'hair':(-2,0),'mouth':(-2,0),'feature':(-3,0),'scar':(-3,0),'nosering':(-3,0)}
SHIFT.update(json.loads(sys.argv[2]) if len(sys.argv)>2 else {})
base=copy.deepcopy(DEF['slots'])
for s in base:
    if s['id'] in SHIFT: s['x']+=SHIFT[s['id']][0]; s['y']+=SHIFT[s['id']][1]
NUDGE=json.loads(sys.argv[3]) if len(sys.argv)>3 else {}
face=['head','ear','whites','pupils','lids','nose','mouth','brows']
def sheet(slot,cat,extra=(),name=None,crop=(16,0,62,46),z=6,cols=6,setkey=None):
    tiles=[]
    items=[i for i,a in enumerate(CAT[cat]) if a]
    for i in items:
        ov={slot:dict(a=i,vis=True)} if not setkey else {slot:dict(set=setkey,frame=i)}
        cv,_=render(over=ov,only=face+[slot]+list(extra),slots=base,nudge=NUDGE)
        im=zoom(cv,crop,z); d=ImageDraw.Draw(im)
        # centre line
        cx=(38.5-crop[0])*z; d.line([cx,0,cx,im.height],fill=(0,255,255,90))
        d.text((3,2),f'{i} {CAT[cat][i]["n"]}',fill=(255,255,0))
        tiles.append(im)
    w,h=tiles[0].size; rows=(len(tiles)+cols-1)//cols
    out=Image.new('RGBA',(cols*(w+4),rows*(h+4)),(0,0,0,255))
    for k,t in enumerate(tiles): out.paste(t,((k%cols)*(w+4),(k//cols)*(h+4)))
    out.save(f'rv_{name or cat}.png'); return out.size
from PIL import ImageDraw
exec(sys.argv[1])
