import psb, numpy as np, pickle
from PIL import Image
W,H,L=psb.read('/mnt/user-data/attachments/23f4d53e-8966-5e7a-aae1-4b221a3000ba/adc125e9-Darrick_puppet_template_v1lrg.psb')
# build tree: list is bottom->top; divider (kind 3) opens a group, folder (kind 1/2) closes it
root={'name':'root','children':[],'visible':True}; stack=[root]
for i,l in enumerate(L):
    l['i']=i
    if l['kind']==3: g={'children':[],'divider':i}; stack.append(g)
    elif l['kind'] in (1,2):
        g=stack.pop(); g.update(name=l['name'],visible=l['visible'],i=i,group=True); stack[-1]['children'].append(g)
    else: stack[-1]['children'].append(l)
pickle.dump((W,H,root),open('tree.pkl','wb'))
def show(g,d=0,path=''):
    for c in g['children'][::-1]:
        if c.get('group'): print('  '*d+('[G] ' if c['visible'] else '[g] ')+c['name']); show(c,d+1)
        else: print('  '*d+('* ' if c['visible'] else '- ')+c['name'], c['rect'])
show(root)
# check scale: is each layer's image constant in 40x40 blocks?
bad=0
for l in L:
    if 'img' in l:
        a=l['img'].astype(int); h,w=a.shape[:2]
        if h%40 or w%40: bad+=1; continue
        b=a.reshape(h//40,40,w//40,40,4)
        if (b.max(axis=(1,3))!=b.min(axis=(1,3))).any(): bad+=1
print('layers not 40-blocky:',bad)
