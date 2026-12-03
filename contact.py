import json, sys, copy
from PIL import Image, ImageDraw
import preview as P
rig=json.load(open('rig.json'))
def sheet(slot, cat=None, crop=None, z=3, extra=None, cols=9):
    base=copy.deepcopy(rig)
    S={s['id']:s for s in base['slots']}
    if slot not in S:
        S[slot]=extra; base['slots'].append(extra)
    if cat: S[slot]['cat']=cat
    n=len(P.CAT[S[slot]['cat']])
    imgs=[]
    for i in range(n):
        S[slot]['a']=i
        cv=P.render(base)
        if crop: cv=cv.crop(crop)
        bg=Image.new('RGBA',cv.size,(40,40,60,255)); bg.alpha_composite(cv)
        imgs.append(bg.resize((cv.width*z,cv.height*z),Image.NEAREST))
    w,h=imgs[0].size; rows=(n+cols-1)//cols
    out=Image.new('RGBA',(cols*(w+4),rows*(h+14)),(10,10,20,255)); d=ImageDraw.Draw(out)
    for i,im in enumerate(imgs):
        x=(i%cols)*(w+4); y=(i//cols)*(h+14); out.paste(im,(x,y+12)); d.text((x+2,y),str(i),fill=(255,255,0))
    out.save(f'cs_{slot}_{S[slot]["cat"]}.png'); print(out.size)
if __name__=='__main__':
    exec(sys.argv[1])
