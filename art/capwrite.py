"""Write captured modular-trouser drawings (cap json) into art/src: regular pieces where they are, body versions offset like their capture."""
import json,sys,shutil; sys.path.insert(0,'art')
from edit import setcell
from show import grid
D=json.load(open(sys.argv[1])); G={64:'#',144:'m',224:'L'}
for k,v in D.items():
    bc,i=k.split(':'); cat=bc.split('_')[0]; W,H=v['W'],v['H']; d=v['d']; pal={}; letters=iter('ABCDEFGHIJKNOPQRSTUVWXYZ'); rows=[]
    for y in range(H):
        r=''
        for x in range(W):
            p=tuple(d[(y*W+x)*4:(y*W+x)*4+4])
            if p[3]==0: r+='.'; continue
            if p[0]==p[1]==p[2] and p[3]==255 and p[0] in G: r+=G[p[0]]; continue
            if p not in pal: pal[p]=next(letters)
            r+=pal[p]
        rows.append(r)
    _,g,x0,y0=grid(cat,int(i))
    lines=open(f'art/src/{cat}_{i}.txt').read().splitlines(); body=[l for l in lines[1:] if not (len(l)>1 and l[1]=='=' and ',' in l)]
    if bc==cat:
        assert len(g)==H and max(len(r) for r in g)==W,(k,len(g),H,W)
        head=[lines[0]]+[f'{c}={",".join(map(str,p))}' for p,c in pal.items()]
    else:
        head=[f'# {bc} {i} cell (modular trousers)']+[f'{c}={",".join(map(str,p))}' for p,c in pal.items()]
        shutil.copy(f'art/src/.{cat}_{i}.npy',f'art/src/.{bc}_{i}.npy'); shutil.copy(f'art/src/.{cat}_{i}.e',f'art/src/.{bc}_{i}.e')
    open(f'art/src/{bc}_{i}.txt','w').write('\n'.join(head+['.'*len(b) for b in body])+'\n')
    setcell(bc,int(i),rows,x0+v['o'][0]-v['ro'][0],y0+v['o'][1]-v['ro'][1],clear=False)
print('written',len(D))
