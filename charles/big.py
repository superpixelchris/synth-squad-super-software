import pickle, numpy as np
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
want={'Body side':['Layer 5','Layer 4','Layer 6','Layer 11','Layer 14','Layer 15','Layer 522','Layer 7','Layer 8'],'Side view':['head old','Layer 17','Layer 16','Layer 19','blemishes']}
f=ImageFont.truetype('/usr/share/fonts/truetype/dejavu/DejaVuSans.ttf',13)
tiles=[]; seen=set()
for g,names in want.items():
    for path,l in leaves(find(root,g)):
        if l['name'] in names and l['visible'] and (l['name'],path.split('/')[-1]) not in seen:
            seen.add((l['name'],path.split('/')[-1]))
            a=l['img'][::S,::S]; ys,xs=np.nonzero(a[...,3]); a=a[ys.min():ys.max()+1,xs.min():xs.max()+1]
            np.save(f"piece_{l['name'].replace(' ','_')}_{path.split('/')[-1].strip('+').replace(' ','_')}.npy",a)
            tiles.append((path.split('/')[-1]+':'+l['name'],a))
Z=8; x=0; out=Image.new('RGB',(2600,1100),(60,60,80)); d=ImageDraw.Draw(out); y=0; rowh=0
for n,a in tiles:
    im=Image.fromarray(a).resize((a.shape[1]*Z,a.shape[0]*Z),Image.NEAREST)
    if x+im.width>2600: x=0; y+=rowh+20; rowh=0
    out.paste(im,(x,y+18),im); d.text((x,y),n,fill=(255,255,120),font=f); x+=im.width+20; rowh=max(rowh,im.height)
out=out.crop((0,0,2600,y+rowh+20)); out.save('big.png'); print(out.size)
