import pickle, numpy as np
from PIL import Image, ImageDraw, ImageFont
W,H,root=pickle.load(open('tree.pkl','rb')); S=40
def find(node,name):
    for c in node['children']:
        if c.get('name')==name: return c
        if c.get('group'):
            r=find(c,name)
            if r: return r
def leaves(node,vis_only=True,path=''):
    for c in node['children']:
        if vis_only and not c['visible']: continue
        if c.get('group'): yield from leaves(c,vis_only,path+'/'+c['name'])
        elif 'img' in c: yield path,c
items=list(leaves(find(root,'Body side')))+list(leaves(find(root,'Side view')))
f=ImageFont.truetype('/usr/share/fonts/truetype/dejavu/DejaVuSans.ttf',11)
Z=5; tiles=[]
for path,l in items:
    a=l['img'][::S,::S]; t,lf=l['rect'][0]//S,l['rect'][1]//S
    cv=Image.new('RGBA',(54,112),(40,40,60,255)); cv.alpha_composite(Image.fromarray(a),(lf,t))
    tiles.append((path.split('/')[-1]+':'+l['name'],cv.resize((54*Z,112*Z),Image.NEAREST)))
cols=8; rows=(len(tiles)+cols-1)//cols
out=Image.new('RGB',(cols*54*Z,rows*(112*Z+16)),(0,0,0)); d=ImageDraw.Draw(out)
for k,(n,im) in enumerate(tiles):
    x=(k%cols)*54*Z; y=(k//cols)*(112*Z+16); out.paste(im,(x,y+16)); d.text((x+2,y+2),n[:40],fill=(255,255,120),font=f)
out.save('layers.png'); print(len(tiles), [n for n,_ in tiles])
