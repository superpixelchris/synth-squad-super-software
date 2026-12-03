import json,sys
from PIL import Image
import os
L=json.load(open('layout_v42.json' if os.environ.get('SRC') else 'layout2.json'))
def find(cat):
    for k,sh in L['layout'].items():
        for s in sh['sections']:
            if s.get('cat')==cat: return k,s
def cell(cat,i):
    import os
    k,s=find(cat); im=Image.open(f"{os.environ.get('SRC','out')}/{k}.png").convert('RGBA')
    cx=s['x']+(i%s['cols'])*s['cw']; cy=s['y']+(i//s['cols'])*s['ch']; return im.crop((cx,cy,cx+s['cw'],cy+s['ch'])),s
CH={64:'D',144:'M',224:'L',248:'H'}
def ascii(c):
    out=[]; other={}
    for y in range(c.height):
        r=''
        for x in range(c.width):
            p=c.getpixel((x,y))
            if p[3]==0: r+='.'
            elif p[0]==p[1]==p[2] and p[0] in CH: r+=CH[p[0]]
            else:
                k=other.setdefault(p[:3],'abcdefghijklmnopqrstuvwxyz'[len(other)]); r+=k
        out.append(r)
    return out,other
if __name__=='__main__':
    cat=sys.argv[1]
    for i in map(int,sys.argv[2:]):
        c,s=cell(cat,i); rows,o=ascii(c); print(cat,i,s['names'][i] if 'names' in s else '',c.size,o)
        for y,r in enumerate(rows):
            if r.strip('.'): print(f'{y:2d} {r}')
