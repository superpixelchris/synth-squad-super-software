import pickle, numpy as np, sys
from PIL import Image, ImageDraw, ImageFont
W,H,root=pickle.load(open('tree.pkl','rb')); S=40
def find(node,name):
    for c in node['children']:
        if c.get('name')==name: return c
        if c.get('group'):
            r=find(c,name)
            if r: return r
def leaves(node,path=''):
    for c in node['children']:
        if c.get('group'): yield from leaves(c,path+'/'+c['name'])
        elif 'img' in c: yield path,c
grp=sys.argv[1]; Z=int(sys.argv[2]); crop=[int(v) for v in sys.argv[3].split(',')]  # x0,y0,x1,y1 in art px
items=list(leaves(find(root,grp)))
f=ImageFont.truetype('/usr/share/fonts/truetype/dejavu/DejaVuSans.ttf',11)
cw,ch=(crop[2]-crop[0])*Z,(crop[3]-crop[1])*Z; tiles=[]
for path,l in items:
    a=l['img'][::S,::S]; t,lf=l['rect'][0]//S,l['rect'][1]//S
    cv=Image.new('RGBA',(54,112),(70,70,90,255)); cv.alpha_composite(Image.fromarray(a),(lf,t)) if lf>=0 and t>=0 else None
    tiles.append(((path.split('/')[-1]+':'+l['name'])[-30:], cv.crop(crop).resize((cw,ch),Image.NEAREST)))
cols=max(1,1500//cw); rows=(len(tiles)+cols-1)//cols
out=Image.new('RGB',(cols*cw,rows*(ch+14)),(0,0,0)); d=ImageDraw.Draw(out)
for k,(n,im) in enumerate(tiles):
    x=(k%cols)*cw; y=(k//cols)*(ch+14); out.paste(im,(x,y+14)); d.text((x+2,y+1),n,fill=(255,255,120),font=f)
out.save(sys.argv[4]); print(len(tiles))
