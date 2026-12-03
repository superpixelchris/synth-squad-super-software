import pickle, numpy as np, collections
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
for g in ['Side View','Body side']:
    for path,l in leaves(find(root,g)):
        a=l['img'][::S,::S]; m=a[...,3]>0
        cnt=collections.Counter(tuple(int(v) for v in p[:3])+(int(p[3]),) for p in a[m])
        t,lf=l['rect'][0]//S,l['rect'][1]//S; ys,xs=np.nonzero(m)
        print(path.split('/')[-1]+':'+l['name'], 'box', lf+xs.min(),t+ys.min(),lf+xs.max(),t+ys.max(), dict(cnt.most_common(8)))
