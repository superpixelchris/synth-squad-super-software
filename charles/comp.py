import pickle, numpy as np, sys
from PIL import Image
W,H,root=pickle.load(open('tree.pkl','rb'))
S=40
def small(l):
    a=l['img'][::S,::S]; t,lf=l['rect'][0]//S,l['rect'][1]//S; return a,t,lf
def compose(node, canvas, force=False):
    for c in node['children']:
        if not (c['visible'] or force): continue
        if c.get('group'): compose(c, canvas)
        elif 'img' in c:
            a,t,lf=small(c); im=Image.fromarray(a); canvas.alpha_composite(im,(lf,t)) if lf>=0 and t>=0 else canvas.paste(im,(lf,t),im)
def find(node,name):
    for c in node['children']:
        if c.get('name')==name: return c
        if c.get('group'):
            r=find(c,name)
            if r: return r
cv=Image.new('RGBA',(W//S,H//S)); compose(root,cv); cv.save('full.png')
for nm in ['Body side','Body front','Front view','Side view','Side view behind']:
    g=find(root,nm); cv=Image.new('RGBA',(W//S,H//S)); compose(g,cv,True); cv.save(nm.replace(' ','_')+'.png')
print(W//S,H//S)
