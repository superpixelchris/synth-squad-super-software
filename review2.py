from r3 import *
from PIL import ImageDraw
import sys
face=['head','ear','whites','pupils','lids','nose','mouth','brows']
def sheet(slot,cat,extra=(),name=None,crop=(16,0,62,46),z=6,cols=6,setkey=None):
    tiles=[]
    for i,a in enumerate(CAT[cat]):
        if not a: continue
        ov={slot:dict(a=i,vis=True)} if not setkey else {slot:dict(set=setkey,frame=i)}
        cv,_=render(over=ov,only=face+[slot]+list(extra))
        im=zoom(cv,crop,z); d=ImageDraw.Draw(im); d.text((3,2),f'{i} {a["n"]}',fill=(255,255,0)); tiles.append(im)
    w,h=tiles[0].size; rows=(len(tiles)+cols-1)//cols
    out=Image.new('RGBA',(cols*(w+4),rows*(h+4)),(0,0,0,255))
    for k,t in enumerate(tiles): out.paste(t,((k%cols)*(w+4),(k//cols)*(h+4)))
    out.save(f'rw_{name or cat}.png'); return out.size
exec(sys.argv[1])
