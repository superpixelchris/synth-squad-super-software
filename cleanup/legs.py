"""Trousers lit from the upper right: the right leg in the light, the left leg half in shadow, a shadow down the left
edge of each leg; waistbands and hems kept as drawn; seams, pockets and rips carried across."""
import sys; sys.path.insert(0,'cleanup')
from redraw import *
from plaid import runs
import copy
def split_run(row,a,b):
    mid=(a+b)/2; cands=[x for x in range(a+2,b-1) if row[x]=='D' and abs(x-mid)<=3]
    if not cands: return [(a,b)]
    c=min(cands,key=lambda x:abs(x-mid)); c2=c+1 if row[c+1]=='D' else c
    return [(a,c-1),(c2+1,b)] if c-1>a and c2+1<b else [(a,b)]
def legs(cat,i,name):
    g,s=grid_of(cat,i,allow=True); old=copy.deepcopy(g); top,bot=extents(g)
    keep=set()
    first_light=next((y for y in range(top,bot+1) if g[y].count('L')>=0.3*sum(1 for c in g[y] if c!='.')), top)
    keep|=set(range(top,first_light))                       # waistband rows above the first light row
    for y in range(first_light+5,bot+1):                     # a hem: a row that is all dark, and everything under it
        rs=runs(g[y])
        if rs and all(all(g[y][x]=='D' for x in range(a,b+1)) for a,b in rs): keep|=set(range(y,bot+1)); break
    n=[['.']*len(g[0]) for _ in g]
    for y in range(top,bot+1):
        if y in keep: n[y]=list(g[y]); continue
        rs=runs(g[y]); joined=False
        if cat!='hips' and len(rs)==1:
            rs2=split_run(g[y],*rs[0]); joined=len(rs2)==2; rs=rs2
        for k,(a,b) in enumerate(rs):
            ia,ib=a+1,b-1; w=max(1,ib-ia)
            frac=0.30 if (cat=='hips' and len(rs)==1) else (0.50 if k==0 and len(rs)>1 else 0.25)
            cut=ia+round(w*frac)
            for x in range(a,b+1):
                if g[y][x] not in ('D','M','L','H'): n[y][x]=g[y][x]; continue
                inner=joined and ((k==0 and x==b) or (k==1 and x==a))      # legs that touch share one seam line
                # sides get the outline; the top and bottom rows only where the drawing had one (they meet the next part)
                edge=(x in (a,b) and not inner) or ((not inside(g,x,y-1) or not inside(g,x,y+1)) and g[y][x]=='D')
                n[y][x]='D' if edge else ('M' if x<=cut else 'L')
        # the gap between two legs that touch: keep the dark crotch line
        if joined:                                           # one dark seam between legs that touch (a second column in mid grey)
            for k2,x in enumerate(range(rs[0][1]+1,rs[1][0])): n[y][x]='D' if k2==0 else 'M'
    carry_details(n, old, skip=lambda x,y: y in keep)
    commit(cat,i,n,name); return n
if __name__=='__main__':
    for i,nm in ((0,'Classic'),(1,'Belted'),(2,'Ripped'),(3,'Slim'),(5,'Regular'),(6,'Joggers'),(7,'Cargo'),(8,'Wide')):
        for cat in ('hips','thighs','calves'): legs(cat,i,nm)
    print('ok')
