"""Plaid that follows the legs: per leg, two thin stripes that stay in the same place on the leg (so they narrow
with it), one-pixel bands every 5 rows, darker where they cross; a shadow down the left edge of each leg."""
import sys; sys.path.insert(0,'cleanup')
from redraw import *
def runs(row):
    out=[]; x=0; W=len(row)
    while x<W:
        if row[x]!='.' :
            a=x
            while x<W and row[x]!='.': x+=1
            out.append((a,x-1))
        else: x+=1
    return out
def plaid(cat,i,name,band0,legsplit=None,keep_rows=()):
    g,s=grid_of(cat,i,allow=True); top,bot=extents(g); n=[['.']*len(g[0]) for _ in g]
    for y in range(top,bot+1):
        if y in keep_rows: n[y]=list(g[y]); continue
        rs=runs(g[y])
        if legsplit is not None and len(rs)==1:            # one run spanning both legs: split it at the gap column
            a,b=rs[0]; rs=[(a,legsplit-1),(legsplit,b)] if a<legsplit<b else rs
            if len(rs)==2: n[y][legsplit-1]='D'; n[y][legsplit]='D'
        for a,b in rs:
            for x in range(a,b+1):
                if legsplit is not None and x in (legsplit-1,legsplit) and len(rs)==2: n[y][x]='D'; continue
                edge=x in(a,b) or (cat=='calves' and y==bot)      # no lines across the joints (hip / knee)
                n[y][x]='D' if edge else 'L'
            ia,ib=a+1,b-1; w=ib-ia
            if w<2: continue
            n[y][ia]='M'                                   # shadow side of the leg
            stripes={ia+round(w*0.35), ia+round(w*0.75)}
            band=(y-band0)%5==0
            for x in range(ia,ib+1):
                if n[y][x]=='D': continue
                if x in stripes or band: n[y][x]='M'      # crossings stay mid grey (a dark dot would read as a loose pixel)
    commit(cat,i,n,name); return n
if __name__=='__main__':
    show(plaid('hips',4,'Plaid',5, keep_rows=(1,2,3)))
    show(plaid('thighs',4,'Plaid',2, legsplit=14))
    show(plaid('calves',4,'Plaid',4))
