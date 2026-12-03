"""Hand-guided redraws following the style guide. Each piece: start from its silhouette, shade by form (light from the
upper right: shadow down the left side, widening toward the hem), then add its details in the mid grey."""
import json, math, sys
from PIL import Image
sys.path.insert(0, 'cleanup'); from dump import cell, ascii, find
COL={'D':(64,64,64,255),'M':(144,144,144,255),'L':(224,224,224,255),'H':(248,248,248,255)}
EXTRA={}
def grid_of(cat,i,allow=False):
    c,s=cell(cat,i); rows,o=ascii(c)
    if o and not allow: raise AssertionError(o)
    for rgb,k in o.items(): COL[k]=rgb+(255,)
    return [list(r) for r in rows], s
def extents(g):
    H=len(g); W=len(g[0]); rows=[y for y in range(H) if any(ch!='.' for ch in g[y])]
    return rows[0], rows[-1]
def inside(g,x,y): return 0<=y<len(g) and 0<=x<len(g[0]) and g[y][x]!='.'
def base_shade(g, shadow=(0.20, 0.16), hem=True, hi=None, rows=None, orig=None):
    """g: mask grid. Returns a new grid: outline D, body L, form shadow M on the left, hem line, optional highlight."""
    top,bot=extents(g); out=[['.']*len(g[0]) for _ in g]
    for y in range(top,bot+1):
        xs=[x for x in range(len(g[0])) if g[y][x]!='.']
        if not xs: continue
        l,r=xs[0],xs[-1]; w=max(1,r-l); v=(y-top)/max(1,bot-top)
        cut=l+round(w*(shadow[0]+shadow[1]*v))
        for x in xs:
            side=not inside(g,x+1,y) or not inside(g,x-1,y)
            vert=not inside(g,x,y+1) or not inside(g,x,y-1)
            # top / bottom edges only keep a line where the drawing had one (a part meeting the next one gets no line)
            edge=side or (vert and (orig is None or orig[y][x]=='D'))
            out[y][x]='D' if edge else ('M' if x<=cut else 'L')
    if hem:
        y=bot-1
        for x in range(len(g[0])):
            if out[y][x]=='L': out[y][x]='M'
    if hi:
        for x,y in hi:
            if out[y][x]=='L': out[y][x]='H'
    return out
def put(g, pts, ch, force=False):
    for x,y in pts:
        if 0<=y<len(g) and 0<=x<len(g[0]) and g[y][x]!='.' and (force or g[y][x]!='D'): g[y][x]=ch
def hline(x0,x1,y): return [(x,y) for x in range(x0,x1+1)]
def vline(x,y0,y1): return [(x,y) for y in range(y0,y1+1)]
def save(cat,i,g,s,name):
    LY=json.load(open('layout2.json')); GM=LY['groupmin'][cat.split('_')[0] if cat.split('_')[-1] in ('thin','big','preg') else cat] if False else None
    W=len(g[0]); H=len(g); im=Image.new('RGBA',(W,H),(0,0,0,0))
    for y in range(H):
        for x in range(W):
            if g[y][x]!='.': im.putpixel((x,y),COL[g[y][x]])
    bb=im.getbbox(); spr=im.crop(bb); f=f'edits/{cat}_{i}.png'; spr.save(f)
    return f, bb
def show(g):
    print('\n'.join(f'{y:2d} '+''.join(r) for y,r in enumerate(g) if ''.join(r).strip('.')))
BODY_KINDS=('thin','big','preg')
def grp(cat): return cat.split('_')[0] if cat.split('_')[0] in ('top','jacket','usleeve','lsleeve') and cat.split('_')[-1] in BODY_KINDS else cat
def commit(cat,i,g,name):
    LY=json.load(open('layout2.json')); GM=LY['groupmin'][grp(cat)]; MG=LY['margin']
    W=len(g[0]); H=len(g); im=Image.new('RGBA',(W,H),(0,0,0,0))
    for y in range(H):
        for x in range(W):
            if g[y][x]!='.': im.putpixel((x,y),COL[g[y][x]])
    bb=im.getbbox(); f=f'edits/{cat}_{i}.png'; im.crop(bb).save(f)
    E=json.load(open('edits.json')); E.setdefault(cat,{})[str(i)]={'file':f,'e':[bb[0]+GM[0]-MG,bb[1]+GM[1]-MG],'n':name}
    json.dump(E,open('edits.json','w'))
def merge_details(new, old, rects, dark=(), only_dark=False, lines_only=False):
    """copy the old piece's lines (its mid / dark pixels inside the rects) onto the new shading, as mid grey
    (dark only for pixels listed in dark, e.g. a neck opening)."""
    for (x0,y0,x1,y1) in rects:
        for y in range(y0,y1+1):
            for x in range(x0,x1+1):
                if not(0<=y<len(new) and 0<=x<len(new[0])): continue
                o=old[y][x]; n=new[y][x]
                if n in ('.','D') or o in ('.','L','H') or (only_dark and o!='D'): continue
                if lines_only:                       # skip flat areas of the old shading: only 1-pixel lines come across
                    nb=lambda xx,yy: 0<=yy<len(old) and 0<=xx<len(old[0]) and old[yy][xx] in ('M','D')
                    if nb(x-1,y) and nb(x+1,y) and nb(x,y-1) and nb(x,y+1): continue
                new[y][x]='D' if (x,y) in dark else 'M'
    return new
def clear(g, rects):
    for (x0,y0,x1,y1) in rects:
        for y in range(y0,y1+1):
            for x in range(x0,x1+1):
                if g[y][x] in ('M',) : g[y][x]='L'
    return g
def components(old, keep):
    """connected groups (4-way) of pixels whose char is in keep"""
    H=len(old); W=len(old[0]); seen=[[False]*W for _ in range(H)]; comps=[]
    for y in range(H):
        for x in range(W):
            if seen[y][x] or old[y][x] not in keep: continue
            st=[(x,y)]; seen[y][x]=True; c=[]
            while st:
                a,b=st.pop(); c.append((a,b))
                for dx,dy in ((1,0),(-1,0),(0,1),(0,-1)):
                    u,v=a+dx,b+dy
                    if 0<=u<W and 0<=v<H and not seen[v][u] and old[v][u] in keep: seen[v][u]=True; st.append((u,v))
            comps.append(c)
    return comps
def carry_details(new, old, maxarea=60, dark_patch=4, skip=lambda x,y: False):
    """bring the old piece's details across: small groups of mid / dark pixels inside the piece (pockets, seams,
    collars, rips). Big groups were the old flat shading and are left out. Interior dark pixels become mid grey,
    except dark patches (rips, holes) of dark_patch pixels or more."""
    interior=lambda x,y: all(0<=y+dy<len(old) and 0<=x+dx<len(old[0]) and old[y+dy][x+dx]!='.' for dx,dy in ((1,0),(-1,0),(0,1),(0,-1)))
    for c in components(old,('M','D')):
        if len(c)>maxarea: 
            # a big group: keep only its 1-pixel line parts that are dark (seams drawn in the old darkest grey)
            for x,y in c:
                if old[y][x]=='D' and interior(x,y) and new[y][x] not in ('.','D') and not skip(x,y):
                    n=sum(1 for dx,dy in ((1,0),(-1,0),(0,1),(0,-1)) if old[y+dy][x+dx]=='D')
                    if n<=2: new[y][x]='M' if new[y][x]=='L' else 'D'
            continue
        dcount=sum(1 for x,y in c if old[y][x]=='D')
        for x,y in c:
            if new[y][x] in ('.','D') or not interior(x,y) or skip(x,y): continue
            if old[y][x]=='D' and dcount>=dark_patch and dcount>len(c)*0.7: new[y][x]='D'
            else: new[y][x]='M' if new[y][x]=='L' else ('D' if old[y][x]=='D' else 'M')
    return new
