import sys; sys.path.insert(0,'cleanup')
from redraw import *
import copy
SH=(0.24,0.10)
# ---------- Pullover ----------
g,s=grid_of('top',6); old=copy.deepcopy(g)
for y in range(33,37):
    for x in range(len(g[0])): g[y][x]='.'
for y in range(25,33):                                     # the hem no longer bulges out past the arm
    for x in range(30,len(g[0])): g[y][x]='.'
for y in range(33,36):
    for x in range(8,30): g[y][x]='X'
for x in range(9,29): g[36][x]='X'
n=base_shade(g, SH, hem=False)
for y in (2,3,4): n[y]=list(old[y])                       # the ribbed collar, as drawn
for x in range(len(n[0])):                                 # the collar's lower edge: one mid line
    if n[5][x] in ('L',): n[5][x]='M'
put(n, hline(10,30,32), 'M')                               # waistband seam
for y in (33,34):
    for x in range(10,29,2):
        if n[y][x]=='L': n[y][x]='M'
put(n, hline(9,29,35), 'M')
put(n, [(22,6),(23,6),(24,7)], 'H')                 # lit right chest
commit('top',6,n,'Pullover'); show(n)
# ---------- Knit ----------
g,s=grid_of('top',9); old=copy.deepcopy(g)
n=base_shade(g, SH, hem=False, orig=old)
merge_details(n, old, [(4,4,30,13)], dark={(x,y) for y in range(9,14) for x in range(15,24) if old[y][x]=='D'})
top,bot=extents(g)
for cx in (15,21):                                        # cables: two rails with a rung every 4 rows (a ladder that reads as a cable)
    for y in range(15,32):
        pts=[(cx,y),(cx+2,y)]+([(cx+1,y)] if (y-15)%4==1 else [])
        for x,yy in pts:
            if n[yy][x]=='L': n[yy][x]='M'
put(n, hline(7,28,32), 'M')                                # rib band seam
for y in range(33,36):
    for x in range(8,28,2):
        if n[y][x]=='L': n[y][x]='M'
put(n, hline(7,28,36), 'M')
put(n, [(24,14),(25,14),(26,15)], 'H')
commit('top',9,n,'Knit')
print('knit'); show(n)
# ---------- Hoodie ----------
g,s=grid_of('top',11); old=copy.deepcopy(g)
for y in range(39,45):                                     # a straight ribbed hem instead of the rounded bag
    for x in range(len(g[0])): g[y][x]='.'
for y in range(39,43):
    for x in range(7,31): g[y][x]='X'
for x in range(8,30): g[43][x]='X'
n=base_shade(g, SH, hem=False)
# the hood and the neck opening (the old upper part): its lines become mid grey, the opening stays dark
merge_details(n, old, [(6,3,22,31)], dark={(x,y) for y in range(3,14) for x in range(9,24) if old[y][x]=='D' and x>=16})
merge_details(n, old, [(23,3,30,31)], only_dark=True)       # the hood on the lit shoulder: just its folds
for y in range(14,24):                                     # drawstrings: two short mid-grey cords
    pass
put(n, vline(17,14,22), 'M'); put(n, vline(21,14,20), 'M')
put(n, [(17,23),(21,21)], 'D')                              # the cord tips
# kangaroo pocket inside the body: opening on top (dark), sides and bottom in mid grey
put(n, hline(12,25,31), 'D')
put(n, [(11,32),(11,33),(26,32),(26,33)], 'M'); put(n, vline(10,34,36), 'M'); put(n, vline(27,34,36), 'M')
put(n, hline(11,26,37), 'M')
put(n, hline(7,30,38), 'M')                                # rib band seam
for y in range(39,42):
    for x in range(9,30,2):
        if n[y][x]=='L': n[y][x]='M'
put(n, hline(7,30,42), 'M')
put(n, [(25,12),(26,12),(26,13)], 'H')
commit('top',11,n,'Hoodie')
print('hoodie'); show(n)
# ---------- Shirt ----------
g,s=grid_of('top',4); old=copy.deepcopy(g)
n=base_shade(g, SH, hem=False, orig=old)
merge_details(n, old, [(5,3,30,13)])                       # the collar
put(n, vline(20,9,36), 'M')                                # the placket (button line)
for y in (14,18,22,26,30,34): put(n, [(19,y)], 'M')         # buttons: 2-pixel clusters on the placket
for y in range(15,20):                                     # the pocket: a clean mid-grey outline
    for x in range(11,16):
        if n[y][x]=='M' and x>=13: n[y][x]='L'
put(n, hline(11,15,15), 'M'); put(n, vline(11,15,19), 'M'); put(n, vline(15,15,19), 'M'); put(n, hline(11,15,19), 'M')
put(n, hline(6,30,36), 'M')
put(n, [(25,12),(26,12),(26,13)], 'H')
commit('top',4,n,'Shirt')
print('shirt'); show(n)
