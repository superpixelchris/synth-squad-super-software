import sys, json; sys.path.insert(0,'cleanup')
from redraw import *
import copy
def lit_cluster(n):
    top,bot=extents(n)
    y=top+4; xs=[x for x in range(len(n[0])) if n[y][x]!='.']
    if not xs: return
    r=xs[-1]
    for x,yy in ((r-4,y),(r-3,y),(r-2,y+1)):
        if n[yy][x]=='L': n[yy][x]='H'
def torso(cat,i,name,sh=(0.24,0.10),allow=False):
    g,s=grid_of(cat,i,allow=allow); old=copy.deepcopy(g)
    n=base_shade(g, sh, hem=False, orig=old)
    for y in range(len(g)):                                   # fixed colours (buckles, prints) stay as drawn
        for x in range(len(g[0])):
            if g[y][x] not in ('.','D','M','L','H'): n[y][x]=g[y][x]
    carry_details(n, old)
    lit_cluster(n)
    commit(cat,i,n,name); return n
if __name__=='__main__':
    for i,nm in ((0,'Pocket'),(1,'Scoop'),(2,'Tee'),(3,'Plain'),(5,'Mockneck'),(13,'Athletic'),(14,'Camisole')): torso('top',i,nm,allow=True)
    for i,nm in ((3,'Waistcoat'),(4,'Vest')): torso('jacket',i,nm,allow=True)
    for i,nm in ((0,'Suit'),(1,'Longcoat'),(6,'Rolled')): torso('jacket',i,nm,sh=(0.14,0.08),allow=True)
    print('ok')
