"""Sleeves are mirrored onto both arms, so they get shading that reads right on both: the outline as drawn, a shadow
along the inner edge (the side toward the body), a lit top edge on the shoulder, and their details carried across."""
import sys; sys.path.insert(0,'cleanup')
from redraw import *
from plaid import runs
import copy
def sleeve(cat,i,name):
    g,s=grid_of(cat,i,allow=True); old=copy.deepcopy(g); top,bot=extents(g)
    keep=set()
    for y in range(top+4,bot+1):                              # a cuff / hem band: an all-dark row and below
        rs=runs(g[y])
        cells=[g[y][x] for a,b in rs for x in range(a,b+1)]
        if cells and cells.count('D')>=0.6*len(cells): keep|=set(range(y,bot+1)); break
    n=copy.deepcopy(g)
    for y in range(top,bot+1):
        if y in keep: continue
        for a,b in runs(g[y]):
            ia,ib=a+1,b-1; w=max(1,ib-ia+1)
            for x in range(ia,ib+1):
                if g[y][x] not in ('M','L','H','D'): continue
                if g[y][x]=='D' and not inside(g,x,y-1): continue           # outline pieces at the top stay
                n[y][x]='M' if x>=ib-round(w*0.28)+1 else 'L'
    carry_details(n, old, skip=lambda x,y: y in keep)
    if cat.startswith('usleeve'):                            # the shoulder catches the light
        y=top+1
        for x in range(len(g[0])):
            if n[y][x]=='L' and inside(g,x,y-1) and n[y-1][x]=='D': n[y][x]='H'
        y=top+2
        for x in range(len(g[0])):
            if n[y][x]=='L' and n[y-1][x]=='D' and n[y][x-1]=='D': n[y][x]='H'
    commit(cat,i,n,name); return n
if __name__=='__main__':
    for c in ('usleeve','usleeve_big'):
        for i,nm in enumerate(['Full','Fitted','Suit','Coat']): sleeve(c,i,nm)
    for c in ('lsleeve','lsleeve_big'):
        for i,nm in enumerate(['Plain','Cuffed','Ribbed','Striped','Baggy','Rolled','Coat']):
            if nm!='Rolled': sleeve(c,i,nm)
    print('ok')
