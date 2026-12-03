import pickle, numpy as np
from PIL import Image
W,H,root=pickle.load(open('tree.pkl','rb')); S=40
def compose(node, canvas, force=False):
    for c in node['children']:
        if not (c['visible'] or force): continue
        if c.get('group'): compose(c, canvas)
        elif 'img' in c:
            a=c['img'][::S,::S]; t,lf=c['rect'][0]//S,c['rect'][1]//S; im=Image.fromarray(a); canvas.paste(im,(lf,t),im) if (lf<0 or t<0) else canvas.alpha_composite(im,(lf,t))
def find(node,name):
    for c in node['children']:
        if c.get('name')==name: return c
        if c.get('group'):
            r=find(c,name)
            if r: return r
out=[]
for body,head in [('Body side','Side View'),('Body front','Front View'),('Body side','Side view behind')]:
    cv=Image.new('RGBA',(W//S,H//S),(60,60,80,255)); compose(find(root,body),cv,True); compose(find(root,head),cv,True); out.append(cv)
r=Image.new('RGBA',(54*3+8,112),(0,0,0,255))
for i,c in enumerate(out): r.paste(c,(i*58,0))
r.resize((r.width*6,r.height*6),Image.NEAREST).save('views.png')
# also Roddy/Charles reference (charles full.png)
