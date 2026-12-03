"""Clean shoe redraws: same silhouettes (so they still fit the legs), consistent dark outline and sole,
light body, a heel-side shadow, details in the mid grey, no single-pixel noise. Writes edits/shoe_N.png + edits.json."""
import json
from PIL import Image
L,M,D=(224,224,224,255),(144,144,144,255),(64,64,64,255)
FIX={'w':(246,247,249,255),'o':(247,118,34,255)}
LY=json.load(open('layout2.json')); s=LY['layout']['shoes']['sections'][0]; GM=LY['groupmin']['shoe']; MG=LY['margin']
sheet=Image.open('out/shoes.png').convert('RGBA')
def cell(i):
    cx=s['x']+(i%s['cols'])*s['cw']; cy=s['y']+(i//s['cols'])*s['ch']; return sheet.crop((cx,cy,cx+s['cw'],cy+s['ch']))
# per shoe: which way the toe points in the sheet, and detail pixels (x, y, colour) in cell coordinates
SPEC={
 0:('L',[(8,11,'M'),(8,12,'M'),(7,13,'M'),(11,12,'M'),(13,12,'M')]),                      # Brogues: toe-cap seam, two brogue holes
 1:('L',[(6,11,'M'),(7,11,'M'),(8,11,'M'),(9,11,'M'),(10,11,'M')]),                        # Loafers: the strap across the instep
 2:('L',[(7,11,'M'),(9,11,'M'),(8,12,'M'),(5,12,'M'),(5,13,'M')]),                          # Oxfords: crossed laces, toe-cap seam
 3:('L',[(7,10,'M'),(9,10,'M'),(11,10,'M')]+[(x,14,'w') for x in range(5,19)]),            # Sneakers: lace ticks, white midsole
 5:('R',[(x,5,'o') for x in range(6,12)]+[(11,11,'M'),(12,12,'M'),(13,13,'M')]+[(x,14,'w') for x in range(3,18)]),  # Hightops
 8:('L',[(x,8,'M') for x in range(7,12)]+[(9,4,'M'),(9,5,'M'),(9,6,'M')]),                 # Boots: shaft seam, ankle crease
 # 9 (Tall, Roddy's) and 10 (Flats, Charles's) keep their own art
 #9:('L',[(17,y,'M') for y in range(2,10)]+[(11,11,'M'),(12,11,'M'),(13,12,'M')]),          # Tall: shaded back of the shaft, ankle crease
 #10:('L',[(x,12,'M') for x in range(8,19)]),                                                # Flats: the top line
}
E=json.load(open('edits.json')); E.setdefault('shoe',{})
for i,(toe,det) in SPEC.items():
    c=cell(i); W,H=c.size; A=[[c.getpixel((x,y))[3]>0 for x in range(W)] for y in range(H)]
    # 1-px spikes on the silhouette (single pixels with one neighbour) go
    for y in range(H):
        for x in range(W):
            if A[y][x] and sum(A[yy][xx] for xx,yy in ((x-1,y),(x+1,y),(x,y-1),(x,y+1)) if 0<=xx<W and 0<=yy<H)<=1: A[y][x]=False
    out=Image.new('RGBA',(W,H),(0,0,0,0))
    rows=[y for y in range(H) if any(A[y])]; bottom=rows[-1]
    for y in rows:
        xs=[x for x in range(W) if A[y][x]]
        for x in xs:
            edge=any(not(0<=xx<W and 0<=yy<H and A[yy][xx]) for xx,yy in ((x-1,y),(x+1,y),(x,y-1),(x,y+1)))
            col=D if (edge or y==bottom) else L
            out.putpixel((x,y),col)
    # heel-side shadow on the row above the sole
    y=bottom-1; xs=[x for x in range(W) if A[y][x] and out.getpixel((x,y))==L]
    if xs:
        mid=(xs[0]+xs[-1])//2
        for x in xs:
            if (toe=='L' and x>mid) or (toe=='R' and x<mid): out.putpixel((x,y),M)
    for x,y,k in det:
        if 0<=x<W and 0<=y<H and A[y][x] and out.getpixel((x,y))!=D: out.putpixel((x,y),{'M':M,'L':L,'D':D}.get(k) or FIX[k])
    bb=out.getbbox(); spr=out.crop(bb); f=f'edits/shoe_{i}.png'; spr.save(f)
    E['shoe'][str(i)]={'file':f,'e':[bb[0]+GM[0]-MG,bb[1]+GM[1]-MG],'n':s['names'][i]}
json.dump(E,open('edits.json','w'))
print('ok', sorted(E['shoe']))
