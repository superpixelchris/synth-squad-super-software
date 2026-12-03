import sys; sys.path.insert(0,'cleanup')
from redraw import *
import copy
SH=(0.24,0.10)
# ---------- Zipup ----------
g,s=grid_of('jacket',5); old=copy.deepcopy(g)
for y in range(41,44):
    for x in range(len(g[0])): g[y][x]='.'
for x in range(10,33): g[41][x]='X'                        # a straight hem, inside the body
for y in range(38,41):
    for x in range(10,33):
        if g[y][x]=='.' and x<=32: g[y][x]='X'
n=base_shade(g, SH, hem=False)
merge_details(n, old, [(8,2,24,30)], dark={(x,y) for y in range(3,23) for x in range(19,25) if old[y][x]=='D'}, lines_only=True)
merge_details(n, old, [(25,2,33,22)], only_dark=True)       # the hood on the lit shoulder: its folds only
put(n, vline(25,22,40), 'M')                               # the zip, one clean line
put(n, [(26,23),(26,24)], 'H')                             # the zip pull catches the light
put(n, [(13,33),(14,32),(15,31),(16,30)], 'M')             # slanted pocket openings
put(n, [(29,30),(30,31),(31,32)], 'M')
put(n, hline(10,32,36), 'M')                               # rib waistband
for y in (37,38,39):
    for x in range(12,32,2):
        if n[y][x]=='L': n[y][x]='M'
put(n, hline(10,32,40), 'M')
put(n, hline(11,31,41), 'M', force=True)                  # no line where it meets the trousers (the old one had none)
commit('jacket',5,n,'Zipup'); print('zipup'); show(n)
# ---------- Denim ----------
g,s=grid_of('jacket',2); old=copy.deepcopy(g)
n=base_shade(g, (0.14,0.08), hem=False, orig=old)                    # an open jacket: the left panel would be all shadow otherwise
merge_details(n, old, [(5,2,34,32)], lines_only=True)
put(n, hline(6,19,33), 'M'); put(n, hline(24,34,33), 'M')  # waistband seam
put(n, [(17,35),(26,35)], 'M')                              # waistband buttons
put(n, [(30,10),(31,10),(31,11)], 'H')
commit('jacket',2,n,'Denim'); print('denim'); show(n)
