import pickle, numpy as np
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
for gname in ['Body side','Side view']:
    for path,l in leaves(find(root,gname)):
        a=l['img'].astype(int); h,w=a.shape[:2]
        blocky = not(h%40 or w%40) and not (a.reshape(h//40,40,w//40,40,4).max(axis=(1,3))!=a.reshape(h//40,40,w//40,40,4).min(axis=(1,3))).any()
        if not l['visible'] and gname=='Body side': pass
        s=a[::S,::S]; ys,xs=np.nonzero(s[...,3])
        if not len(ys): continue
        t,lf=l['rect'][0]//S,l['rect'][1]//S
        print(f"{'V' if l['visible'] else ' '} {'' if blocky else 'NOTBLOCKY'} {path.split('/')[-1]}:{l['name']}  box x{lf+xs.min()}-{lf+xs.max()} y{t+ys.min()}-{t+ys.max()}")
