import os
import json, math
import numpy as np
from PIL import Image
OLD={k:Image.open(k+'.png').convert('RGBA') for k in ['skin','hair','mouths','tops','bottoms','accessories']}
OLD['mouthsF']=Image.open('mouths_female.png').convert('RGBA')   # same layout as mouths.png, lips painted in marker blue
# Lipstick is a plain pixel-art layer over the main mouth: mouths_lipstick.png has the mouth sheet's layout (one lipstick
# frame in the same cell as each mouth frame), in the light grey that recolours to the lipstick colour. Edit it in the tool.
OLD['mouthsF']=Image.open('mouths_lipstick.png').convert('RGBA')
C=json.load(open('catalog.json')); D=json.load(open('defaults.json'))
slots=D['slots']; nudge=D['nudge']; ORIG_NUDGE=json.loads(json.dumps(nudge))
# split face marks: indices 8,9 are scars
feat=C['feature']; C['scar']=[dict(feat[8],n='Scar 1'),dict(feat[9],n='Scar 2')]
C['feature']=[a for i,a in enumerate(feat) if i not in (8,9)]
for i,a in enumerate(C['feature']): a['n']=f'Face mark {i+1}'
# One-word names for every variant (by index)
NAMES={'head': ['Oval', 'Round', 'Broad', 'Long', 'Square', 'Pointed', 'Cleft', 'Jowly', 'Heart'], 'top': ['Pocket', 'Scoop', 'Tee', 'Plain', 'Shirt', 'Mockneck', 'Pullover', 'Waistcoat', 'Vest', 'Knit', 'Jacket', 'Hoodie', 'Utility', 'Athletic', 'Camisole'], 'usleeve': ['Full', 'Fitted'], 'lsleeve': ['Plain', 'Cuffed', 'Ribbed', 'Striped', 'Baggy'], 'hair': ['Afro', 'Swept', 'Flicked', 'Tied', 'Sleek', 'Fringed', 'Ringlets', 'Mullet', 'Shaggy', 'Curly', 'Bob', 'Asymmetric', 'Updo', 'Messy', 'Pageboy', 'Tousled', 'Topknot', 'Ponytail', 'Rattail', 'Buns', 'Crew', 'Emo', 'Swoop', 'Classic', 'Sidepart', 'Tapered', 'Textured', 'Spiky', 'Sideburns', 'Quiff', 'Flattop', 'Hightop', 'Coils', 'Cornrows', 'Balding'], 'mustache': ['Curled', 'Horseshoe', 'Chevron', 'Pencil', 'Walrus', 'Handlebar', 'Imperial', 'Fumanchu'], 'beard': ['Patch', 'Stubble', 'Goatee', 'Circle', 'Vandyke', 'Full', 'Bushy', 'Boxed', 'Chinstrap', 'Jawline'], 'mouthOne': ['Hint', 'Sly', 'Crooked', 'Pout', 'Lick', 'Shout', 'Grin', 'Laugh', 'Clench', 'Sneer', 'Smirk', 'Grimace', 'Gasp', 'Yell', 'Tongue'], 'nose': ['Button', 'Straight', 'Round', 'Narrow', 'Bulbous', 'Upturned', 'Wide', 'Angled', 'Broad', 'Roman', 'Hooked'], 'feature': ['Creases', 'Blush', 'Cheekbones', 'Eyebags', 'Freckles', 'Mole', 'Beautymark', 'Dimples', 'Blemish'], 'scar': ['Slash', 'Stitched'], 'hips': ['Classic', 'Belted', 'Ripped', 'Slim', 'Plaid', 'Regular', 'Joggers', 'Cargo', 'Wide'], 'skirt': ['Maxi', 'Midi', 'Mini'], 'uarm': ['Thin', 'Medium', 'Thick'], 'larm': ['Thin', 'Medium', 'Thick'], 'hand': ['Relaxed', 'Pointing', 'Fist', 'Reaching', 'Thumbsdown', 'Thumbsup', 'Downpoint', 'Open'], 'tattoo': ['Tally', 'Serpent', 'Anchor', 'Crown', 'Hook', 'Tribal', 'Heart'], 'glasses': ['Aviators', 'Mirrored', 'Round', 'Wire', 'Square', 'Wayfarers', 'Shades'], 'hat': ['Laurel', 'Skullcap', 'Beret', 'Beanie', 'Clip', 'Bobble', 'Cap', 'Headphones', 'Headscarf', 'Headband'], 'neckwear': ['Chain', 'Necklace', 'Pendant', 'Bowtie', 'Bandana', 'Tie', 'Lanyard', 'Choker', 'Scarf'], 'shoe': ['Brogues', 'Loafers', 'Oxfords', 'Sneakers', 'Skate', 'Hightops', 'Slipons', 'Heels', 'Boots'], 'thighs': ['Classic', 'Belted', 'Ripped', 'Slim', 'Plaid', 'Regular', 'Joggers', 'Cargo', 'Wide'], 'calves': ['Classic', 'Belted', 'Ripped', 'Slim', 'Plaid', 'Regular', 'Joggers', 'Cargo', 'Wide']}
NAMES.update(lids=['Open','Sleepy','Squint','Drowsy','Wince','Narrow','Wide','Closed'],whites=['Whites'],nosering=['Ring'])
for cat,names in NAMES.items():
    for i,nm in enumerate(names):
        if cat in C and i<len(C[cat]) and C[cat][i]: C[cat][i]['n']=nm
C['mouth_set4']=[]; C['mouth_set5']=[]
for _c in ('mouth_fneutral','mouth_fhappy','mouth_fsad','mouthOneF','lidsF','mouth_mneutral','mouth_mhappy','mouth_msad','mouthOneM','mouth_sneutral','mouth_shappy','mouth_ssad','mouthOneS'): C[_c]=[None]*(15 if _c.startswith('mouthOne') else 9 if _c=='lidsF' else 12)
C['cape']=[]; C['mantle']=[]; C['badge']=[]   # Darrick's cape (behind the body) and fur shoulders (over the arms), from edits.json   # Frank's gold-tooth mouths (from edits.json)
# Lipstick mouths: cut each frame from the female sheet using the same 16px source cell as the original frame,
# so they line up exactly. A cell with nothing drawn falls back to the original frame.
FA=np.array(OLD['mouthsF'])[:,:,3]>0
def female(a):
    cx,cy=a['r'][0]-a['o'][0],a['r'][1]-a['o'][1]; sub=FA[cy:cy+16,cx:cx+16]
    if not sub.any(): return None                  # no lipstick drawn for this frame
    ys,xs=np.nonzero(sub)
    return dict(n=a['n'],s='mouthsF',r=[cx+int(xs.min()),cy+int(ys.min()),int(xs.max()-xs.min()+1),int(ys.max()-ys.min()+1)],o=[int(xs.min()),int(ys.min())])
for src,dst in (('mouth_neutral','mouth_lneutral'),('mouth_happy','mouth_lhappy'),('mouth_sad','mouth_lsad'),('mouthOne','mouthOneL')):
    C[dst]=[female(a) for a in C[src]]
fs=next(s for s in slots if s['id']=='feature')
sc=dict(fs,id='scar',name='Face scars',cat='scar',a=-1)
slots.insert(slots.index(fs)+1,sc)
ms=next(s for s in slots if s['id']=='mouth')
lp=dict(id='lips',name='Lipstick',cat='mouth_lneutral',g='head',a=0,color='#e83f41',tint='smart',strength=1,vis=True,link=None,linked=False,
        pair=False,x=ms['x'],y=ms['y'],axis=0,spread=0,role='lips',tone=5)
slots.insert(slots.index(ms)+1,lp)
# a cape hangs behind the whole body; shoulder pieces (fur, pads) sit over the arms. Their pieces carry their own positions.
_base=dict(g='body',a=-1,color='#a22633',tint='smart',strength=1,vis=True,link=None,linked=False,pair=False,x=0,y=0,axis=0,spread=0)
if not any(s['id']=='cape' for s in slots): slots.insert(0,dict(_base,id='cape',name='Cape',cat='cape'))
if not any(s['id']=='mantle' for s in slots): slots.insert([s['id'] for s in slots].index('neckwear')+1,dict(_base,id='mantle',name='Shoulders',cat='mantle',color='#c0cbdc'))
if not any(s['id']=='badge' for s in slots): slots.insert([s['id'] for s in slots].index('neckwear')+1,dict(_base,id='badge',name='Badge',cat='badge',color='#feae34',tint='none'))   # a pin badge (the Music Shed's), set on the wearer's left chest by a rule
BLUE={'skin','hair','tops','mouths','mouthsF'}
MOUTH=['mouth_neutral','mouth_happy','mouth_sad','mouth_lneutral','mouth_lhappy','mouth_lsad','mouth_set4','mouth_set5','mouth_fneutral','mouth_fhappy','mouth_fsad','mouth_mneutral','mouth_mhappy','mouth_msad','mouth_sneutral','mouth_shappy','mouth_ssad','mouthOne','mouthOneL','mouthOneF','mouthOneM','mouthOneS']
NSETS=17
BODY_KINDS=('thin','big','preg')
# body-type versions share their regular part's cell size and position, so one slot can show any of them
group=lambda c: 'mouth' if c in MOUTH else 'lids' if c=='lidsF' else (c.split('_')[0] if c.split('_')[0] in ('top','jacket','usleeve','lsleeve','hips','thighs','calves','skirt') and c.split('_')[-1] in BODY_KINDS else c)
pairs={s['cat'] for s in slots if s.get('pair')}
# Shoes were painted in fixed colours, so recolouring only touched a few pixels. Repaint each shoe's body
# into the recolourable blue-grey ramp (M main, P partial shadow, O dark/outline); anything not listed
# (white soles & laces, red/orange accents, skin) keeps its colour.
M,P,O,H=(192,203,220),(139,155,180),(30,32,44),(246,247,249)
REPAINT={'shoe':{
 0:{(59,30,17):M,(57,66,96):P,(47,51,65):O},
 1:{(91,50,47):M,(59,30,17):P,(47,51,65):O},
 2:{(39,33,29):M,(154,168,188):H},
 4:{(65,119,160):M,(51,93,125):P},
 5:{(255,255,255):M,(222,225,232):P,(139,155,180):O},
 6:{(222,225,232):M,(192,203,220):P},
 7:{(57,66,96):M,(90,105,136):M,(47,51,65):P},
 8:{(47,51,65):M,(90,105,136):M,(39,33,29):P,(139,155,180):H,(192,203,220):H}}}
# Every recolourable pixel ends up as one of three greys (light / mid / dark), the same on every sheet.
# The level is read the way the tool's recolouring has always read it, so each pixel keeps its role:
#   blue-grey sheets: fill 192,203,220 -> light, shade 139,155,180 -> mid, outline -> dark
#   grey sheets:      255 -> light, 227 -> mid, 176 and outline -> dark
# Fixed colours (teeth, tongues, gold, soles, lipstick marker, pupils, eye whites...) are left alone.
GREY_LIGHT,GREY_MID,GREY_DARK=224,144,64
KEEP_CATS={'pupils','whites'}
SHADE_LUM=0.3*139+0.59*155+0.11*180; BLUE_BASE=0.3*192+0.59*203+0.11*220
def normalise_greys(img,secs):
    a=np.array(img).astype(np.int32); out=a.copy()
    for s in secs:
        if s.get('cat') in KEEP_CATS: continue
        y0,y1=s['y'],s['y']+s['rows']*s['ch']; x0,x1=s['x'],s['x']+s['cols']*s['cw']
        sub=a[y0:y1,x0:x1]; r,g,b,al=sub[...,0],sub[...,1],sub[...,2],sub[...,3]
        canon=(r==g)&(g==b)&((r==GREY_LIGHT)|(r==GREY_MID)|(r==GREY_DARK)|(r==248))   # already one of the greys (248 = the highlight)
        Lp=0.3*r+0.59*g+0.11*b; vis=(al>0)&~canon; blue=s.get('ramp','blue')!='grey'
        outline=vis&(Lp<45)
        bramp=vis&~outline&(b>r+15)&(b>=g)&(r>80)
        gramp=vis&~outline&~bramp&(not blue)&((np.maximum(np.maximum(r,g),b)-np.minimum(np.minimum(r,g),b))<16)&(np.minimum(np.minimum(r,g),b)>=140)
        lvl=np.full(r.shape,-1)
        lvl[outline]=0
        fb=Lp/BLUE_BASE; Pb=SHADE_LUM/BLUE_BASE; Db=0.45
        lvl[bramp]=np.where(fb[bramp]<=(Db+Pb)/2,0,np.where(fb[bramp]<(Pb+1)/2,1,2))
        fg=Lp/255; Pg=227/255; Dg=176/255
        lvl[gramp]=np.where(fg[gramp]<=(Dg+Pg)/2,0,np.where(fg[gramp]<(Pg+1)/2,1,2))
        o=out[y0:y1,x0:x1]
        for k,v in ((0,GREY_DARK),(1,GREY_MID),(2,GREY_LIGHT)):
            m=lvl==k; o[m,0]=v; o[m,1]=v; o[m,2]=v
    return Image.fromarray(out.astype(np.uint8))

# Optional lit edges (lit.json): the highlight grey on the upper-right edge of clothes, as if lit from the upper right.
# single parts: right edge (upper 2/3) + top edge (right half); shoes are drawn facing the other way; paired parts
# (sleeves) are mirrored on the other arm, so they only get the top edge.
LIT=json.load(open('lit.json')) if os.path.exists('lit.json') else {}
GREY_HI=248
def lit_edges(img,secs):
    if not LIT.get('enabled'): return img
    a=np.array(img).astype(np.int32); H,W=a.shape[:2]
    for s in secs:
        cat=s.get('cat'); base=cat.split('_')[0] if cat else None
        if base not in LIT.get('cats',{}): continue
        mode=LIT['cats'][base]; skip=set(LIT.get('skip',{}).get(cat,[]))
        for i in range(s['cols']*s['rows']):
            if i in skip: continue
            cx=s['x']+(i%s['cols'])*s['cw']; cy=s['y']+(i//s['cols'])*s['ch']
            c=a[cy:cy+s['ch'],cx:cx+s['cw']]; al=c[...,3]>0
            if not al.any(): continue
            g=np.where(al&(c[...,0]==c[...,1])&(c[...,1]==c[...,2]),c[...,0],-1)
            ys,xs=np.nonzero(al); y0,y1,x0,x1=ys.min(),ys.max(),xs.min(),xs.max(); mx=(x0+x1)/2; ylim=y0+(y1-y0)*2/3
            ch,cw=g.shape
            def outside(x,y): return not(0<=x<cw and 0<=y<ch) or not al[y,x]
            def edge(x,y,dx,dy):   # the neighbour that way is the outline (then nothing) or nothing
                nx,ny=x+dx,y+dy
                if outside(nx,ny): return True
                return g[ny,nx]==64 and outside(nx+dx,ny+dy)
            hi=np.zeros_like(al)
            for y in range(ch):
                for x in range(cw):
                    if g[y,x]!=224: continue
                    if mode=='single':
                        if (edge(x,y,1,0) and y<=ylim) or (edge(x,y,0,-1) and x>=mx): hi[y,x]=True
                    elif mode=='flipped':
                        if (edge(x,y,-1,0) and y<=ylim) or (edge(x,y,0,-1) and x<=mx): hi[y,x]=True
                    elif mode=='shoulder':     # tops & jackets: their sides sit behind the arms, so only the lit shoulder
                        if edge(x,y,0,-1) and x>=mx: hi[y,x]=True
                    else:
                        if edge(x,y,0,-1): hi[y,x]=True
            # no lone highlight pixels
            keep=hi.copy()
            for y,x in zip(*np.nonzero(hi)):
                if not any(hi[yy,xx] for yy in range(max(0,y-1),min(ch,y+2)) for xx in range(max(0,x-1),min(cw,x+2)) if (yy,xx)!=(y,x)): keep[y,x]=False
            c[keep,0]=GREY_HI; c[keep,1]=GREY_HI; c[keep,2]=GREY_HI
    return Image.fromarray(a.astype(np.uint8))

# Glasses lenses are see-through: lens pixels keep their colour but get some transparency (the eyes show faintly).
LENS_ALPHA=200       # dark and mirrored lenses (of 255)
LENS_ALPHA_COL=165   # coloured 3D lenses
def _isgrey(c): return c[0]==c[1]==c[2]
LENS={
 ('glasses','Aviators'): lambda c,up: not (c[0]>200 and c[1]>150 and c[2]<120),        # everything but the gold frame
 ('glasses','Mirrored'): lambda c,up: False,                                          # solid mirror lenses (drawn in their own colours)
 ('glasses','Wayfarers'): lambda c,up: up,                                              # below the top bar
 ('glasses','Shades'): lambda c,up: not _isgrey(c),
 ('glasses','3D'): lambda c,up: not _isgrey(c),
 ('neckwear','3D glasses'): lambda c,up: not _isgrey(c),
}
def lens_alpha(img,secs):
    a=np.array(img)
    for s in secs:
        cat=s.get('cat')
        for i,n in enumerate(s.get('names') or []):
            f=LENS.get((cat,n))
            if not f: continue
            cx=s['x']+(i%s['cols'])*s['cw']; cy=s['y']+(i//s['cols'])*s['ch']; c=a[cy:cy+s['ch'],cx:cx+s['cw']]
            op=c[...,3]>0; hit=np.zeros_like(op)
            for y in range(c.shape[0]):
                for x in range(c.shape[1]):
                    if op[y,x] and f(tuple(int(v) for v in c[y,x,:3]), y>0 and op[y-1,x]): hit[y,x]=True
            c[hit,3]=LENS_ALPHA if n not in ('3D','3D glasses') else LENS_ALPHA_COL
    return Image.fromarray(a)
def repaint(im,m):
    a=np.array(im); src=a.copy()        # match against the original pixels so swaps never chain
    for s,dst in m.items():
        k=(src[:,:,0]==s[0])&(src[:,:,1]==s[1])&(src[:,:,2]==s[2])&(src[:,:,3]>0); a[k,:3]=dst
    return Image.fromarray(a)
FX=json.load(open('fixes.json'))
for cat,items in C.items():
    g=FX['G'].get(cat); v=FX['V'].get(cat,{})
    for i in range(len(items)):
        add=[0,0]
        if g: add=[add[0]+g[0],add[1]+g[1]]
        if str(i) in v: add=[add[0]+v[str(i)][0],add[1]+v[str(i)][1]]
        if add!=[0,0]:
            base=nudge.setdefault(cat,{}).get(str(i),[0,0]); nudge[cat][str(i)]=[base[0]+add[0],base[1]+add[1]]
# Your pixel edits (from the tool's "Export sheet edits", cut into per-variant sprites by bake_sheets.py).
# Each edited variant uses its own sprite and sits at an exact position in its cell; deleted ones leave an empty cell.
EDITS=json.load(open('edits.json')) if os.path.exists('edits.json') else {}
EDIT_POS={}
for cat,items in EDITS.items():
    if cat not in C: C[cat]=[]
    orig_src=next((a['s'] for a in C[cat] if a),None) or next((a['s'] for a in C.get(cat.rsplit('_',1)[0],[]) if a and cat.rsplit('_',1)[-1] in BODY_KINDS),None)   # (a body version takes its regular part's colour ramp)
    for si,ed in sorted(items.items(),key=lambda kv:int(kv[0])):
        i=int(si)
        while len(C[cat])<=i: C[cat].append(None)
        if ed.get('deleted'): C[cat][i]=None; continue
        key=f'edit:{cat}:{i}'; OLD[key]=Image.open(ed['file']).convert('RGBA')
        if orig_src in BLUE or orig_src is None: BLUE.add(key)
        name=(C[cat][i] or {}).get('n') or ed.get('n') or f'{cat} {i+1}'
        C[cat][i]=dict(n=name,s=key,r=[0,0,OLD[key].width,OLD[key].height],o=[0,0])
        EDIT_POS[(cat,i)]=ed['e']
# lipstick mouths share their original frame's position fixes
# (plus any alignment fixes of their own, made on the Lipstick layer)
for src,dst in (('mouth_neutral','mouth_lneutral'),('mouth_happy','mouth_lhappy'),('mouth_sad','mouth_lsad'),('mouthOne','mouthOneL')):
    own=FX['V'].get(dst,{})
    m=json.loads(json.dumps(nudge.get(src,{})))
    for i,v in own.items(): o=m.get(i,[0,0]); m[i]=[o[0]+v[0],o[1]+v[1]]
    if m: nudge[dst]=m
# names you gave variants in the tool (art pack renames and new variants), from bake_changes.py
NM=json.load(open('names.json')) if os.path.exists('names.json') else {}
for cat,m in NM.items():
    for si,n in m.items():
        i=int(si)
        if cat in C and i<len(C[cat]) and C[cat][i]: C[cat][i]['n']=n
# ---- what some pieces really are (renamed), and pieces that moved category ----
RENAME={'hat':{0:'Flat cap',2:'Turban'},'neckwear':{6:'Stethoscope',9:'3D glasses'}}
for cat,m in RENAME.items():
    for i,n in m.items():
        if i<len(C[cat]) and C[cat][i]: C[cat][i]['n']=n
def canon_grey(im):          # grey-ramp sprite -> the shared light / mid / dark greys
    a=np.array(im).copy()
    for src,dst in ((255,224),(227,144),(176,64)):
        k=(a[...,0]==src)&(a[...,1]==src)&(a[...,2]==src)&(a[...,3]>0); a[k,:3]=dst
    return Image.fromarray(a)
# the 'Clip' headwear is a mohican: it moves to the hairstyles (its hat cell stays empty so saved looks keep their hats)
_slot={s['id']:s for s in slots}
_h=C['hat'][4]
if _h and _h['n']=='Clip':
    r=_h['r']; OLD['mohican']=canon_grey(OLD[_h['s']].crop((r[0],r[1],r[0]+r[2],r[1]+r[3])))
    nd=nudge.get('hat',{}).get('4',[0,0]); dx=_slot['hat']['x']-_slot['hair']['x']; dy=_slot['hat']['y']-_slot['hair']['y']
    _mo=dict(n='Mohican',s='mohican',r=[0,0,r[2],r[3]],o=[_h['o'][0]+nd[0]+dx,_h['o'][1]+nd[1]+dy])
    if len(C['hair'])>43 and C['hair'][43] is None: C['hair'][43]=_mo; _mi=43      # (it keeps its place when later hairstyles come after it)
    else: C['hair'].append(_mo); _mi=len(C['hair'])-1
    nudge.get('hair',{}).pop(str(_mi),None)
    C['hat'][4]=None
# the 'Laurel' headwear is a flat cap: redrawn as one (low flat crown, the front panel over a short peak), in the
# recolourable greys so it takes the hat colour
_f=C['hat'][0]
if _f:
    FLAT=["....DDDDDDDDDDDDDD........",
          "..DDLLLLLLLLLLLLLLDD......",
          ".DLLLLLLLMLLLLLLLLLLDD....",
          "DLLLLLLLLMLLLLLLLLLLLLDD..",
          "DLLMMMMMMMMMMMMMMMMMMLLLD.",
          "DLMMDDDDDDDDDDDDDDDDMMMMMD",
          "DMMD..............DMMMMMD.",
          "DDD................DDDDD.."]
    PAL={'L':(255,255,255,255),'M':(227,227,227,255),'D':(176,176,176,255),'.':(0,0,0,0)}
    a=np.array([[PAL[ch] for ch in row] for row in FLAT],np.uint8)
    OLD['flatcap']=Image.fromarray(a)
    C['hat'][0]=dict(n='Flat cap',s='flatcap',r=[0,0,a.shape[1],a.shape[0]],o=list(_f['o']))
# the headband reaches across a whole standard head (19 px wide, wrapping round the sides)
_b=C['hat'][9]
if _b and _b['n']=='Headband':
    W=19; a=np.zeros((2,W,4),np.uint8)
    a[0,1:,:]=(255,255,255,255); a[1,:,:]=(227,227,227,255)
    a[0,1,:3]=176; a[1,0,:3]=176; a[0,W-1,:3]=176; a[1,W-1,:3]=176      # darker ends where it turns round the head
    OLD['headband']=Image.fromarray(a)
    C['hat'][9]=dict(n='Headband',s='headband',r=[0,0,W,2],o=[_b['o'][0]-2,_b['o'][1]])
# effective offsets
eff={}
for cat,items in C.items():
    L=[]
    for i,a in enumerate(items):
        if a is None: L.append(None); continue
        if (cat,i) in EDIT_POS: L.append(tuple(EDIT_POS[(cat,i)])); continue
        nd=nudge.get(cat,{}).get(str(i),[0,0])
        ox=0 if cat in pairs else a['o'][0]
        L.append((ox+nd[0],a['o'][1]+nd[1]))
    eff[cat]=L
G={}
for cat,items in C.items():
    g=group(cat); G.setdefault(g,[]).extend((e,a) for e,a in zip(eff[cat],items) if a is not None)
M=1  # margin
cell={}; mn={}
for g,L in G.items():
    if not L: continue
    mx=min(e[0] for e,a in L); my=min(e[1] for e,a in L); mn[g]=(mx,my)
    W=max(e[0]-mx+M+a['r'][2] for e,a in L)+M; H=max(e[1]-my+M+a['r'][3] for e,a in L)+M
    cell[g]=(int(math.ceil(W/4)*4), int(math.ceil(H/4)*4))
SHEETS=[
 ('head','Head',[('head',5),('ear',2),('neck',2),('collar',2)]),
 ('torso','Upper torso clothes',[('top',6),('hood',2),('usleeve',3),('lsleeve',4),('jacket',4),('top_thin',6),('top_big',6),('top_preg',6),('jacket_thin',4),('jacket_big',4),('jacket_preg',4),('usleeve_big',3),('lsleeve_big',4),('mantle',3),('cape',2)]),
 ('hair','Hair',[('hair',7),('hairback',4)]),
 ('facial','Facial hair & eyebrows',[('brows',4),('mustache',6),('beard',6)]),
 ('mouth','Mouth',[('SETS',NSETS),('mouthOne',8),('mouthOneL',8),('mouthOneF',8),('mouthOneM',8),('mouthOneS',8)]),
 ('face','Face',[('whites',2),('pupils',2),('lids',6),('lidsF',6),('nose',9),('feature',7)]),
 ('legs','Legs',[('hips',7),('thighs',7),('calves',7),('skirt',5),('hips_thin',7),('hips_big',7),('thighs_big',7),('calves_big',7),('skirt_thin',5),('skirt_big',5)]),
 ('arms','Arms',[('uarm',5),('larm',5)]),
 ('hands','Hands',[('hand',6)]),
 ('scars','Scars & tattoos',[('tattoo',6),('scar',3)]),
 ('accessories','Accessories',[('glasses',6),('hat',5),('neckwear',7),('nosering',2),('earring',2),('badge',2)]),
 ('shoes','Shoes',[('shoe',7)]),
 ('props','Props',[('prop',6)]),
]
LABEL={'head':'Heads','ear':'Ears','neck':'Neck','collar':'Collarbone','top':'Tops','hood':'Hood','usleeve':'Upper sleeves','lsleeve':'Lower sleeves',
 'hair':'Hairstyles','brows':'Eyebrows (rows = style, cols = angry/worried/neutral/skeptical)','mustache':'Mustaches','beard':'Beards',
 'SETS':'Mouth sets (cols = Neutral/Happy/Sad, the same three with lipstick, then 2 spare, then Frank gold-tooth Neutral/Happy/Sad, then the artist set Neutral/Happy/Sad, then Sophia\'s lipstick set; rows = phonemes)','mouthOne':'One-off mouths','mouthOneL':'One-off mouths with lipstick','mouthOneF':"Frank's one-off mouths (gold tooth)",'mouthOneM':"The artist's one-off mouths (Timi, Lauren, Darrick)",'mouthOneS':"Sophia's one-off mouths (lipstick)",'cape':'Capes (behind the body)','mantle':'Shoulder pieces (over the arms)','whites':'Eye whites','pupils':'Pupils',
 'lids':'Eyelids (#8 = Closed, used for blinking)','lidsF':"Frank's eyelids (same order; #8 = Closed)",'nose':'Noses','feature':'Face marks','hips':'Hips','thighs':'Thighs','calves':'Calves','skirt':'Skirts','hips_thin':'Hips: thin body (1px narrower each side)','hips_big':'Hips: big body (1px wider each side)','thighs_big':'Thighs: big body (each leg 1px wider on its outer side)','calves_big':'Calves: big body (each leg 1px wider on its outer side)','skirt_thin':'Skirts: thin body','skirt_big':'Skirts: big body',
 'uarm':'Upper arms','larm':'Lower arms','hand':'Hands','tattoo':'Tattoos','scar':'Face scars','glasses':'Glasses','hat':'Headwear','neckwear':'Neckwear',
 'nosering':'Nose rings','shoe':'Shoes','hairback':'Back hair (shown with long hairstyles)','earring':'Earrings','badge':'Badges (pinned on the left chest of the jacket or top)','jacket':'Jackets (worn over the top)','top_thin':'Tops: thin body','top_big':'Tops: big body','top_preg':'Tops: pregnant','jacket_thin':'Jackets: thin body','jacket_big':'Jackets: big body','jacket_preg':'Jackets: pregnant','usleeve_big':'Upper sleeves: big body (thick arms)','lsleeve_big':'Lower sleeves: big body (thick arms)','prop':'Props (held items; draw them so the hand grips the same spot as the others)'}
layout={}; images={}
for key,name,secs in SHEETS:
    blocks=[]
    for cat,cols in secs:
        if cat=='SETS':
            cw,ch=cell['mouth']; rows=12; cats=MOUTH[:NSETS]
            blocks.append(dict(kind='cols',cats=cats,cols=NSETS,rows=rows,cw=cw,ch=ch,label=LABEL[cat]))
        else:
            n=len(C[cat]); cap=max(n+1,math.ceil(n*1.5)); rows=math.ceil(cap/cols)
            cw,ch=cell.get(group(cat),(8,8))
            blocks.append(dict(kind='grid',cat=cat,cols=cols,rows=rows,cw=cw,ch=ch,label=LABEL[cat]))
    W=max(b['cols']*b['cw'] for b in blocks); W=max(W,96)
    x=y=0; shelfH=0
    for b in blocks:
        bw=b['cols']*b['cw']; bh=b['rows']*b['ch']
        if x+bw>W: x=0; y+=shelfH; shelfH=0
        b['x']=x; b['y']=y; x+=bw; shelfH=max(shelfH,bh)
    H=y+shelfH
    W=int(math.ceil(W/16)*16); H=int(math.ceil(H/16)*16)
    img=Image.new('RGBA',(W,H),(0,0,0,0))
    secs_out=[]
    for b in blocks:
        cats=b['cats'] if b['kind']=='cols' else [b['cat']]
        for ci,cat in enumerate(cats):
            g=group(cat); mx,my=mn.get(g,(M,M))
            for i,(e,a) in enumerate(zip(eff[cat],C[cat])):
                if a is None: continue
                if b['kind']=='cols': col,row=ci,i
                else: col,row=i%b['cols'],i//b['cols']
                cx=b['x']+col*b['cw']; cy=b['y']+row*b['ch']
                px=cx+e[0]-mx+M; py=cy+e[1]-my+M
                r=a['r']; spr=OLD[a['s']].crop((r[0],r[1],r[0]+r[2],r[1]+r[3]))
                if cat in REPAINT: spr=repaint(spr,REPAINT[cat].get(i,{}))
                img.alpha_composite(spr,(int(px),int(py)))
        sec=dict(kind=b['kind'],x=b['x'],y=b['y'],cw=b['cw'],ch=b['ch'],cols=b['cols'],rows=b['rows'],label=b['label'])
        if b['kind']=='cols': sec['cats']=cats; sec['ramp']='blue'
        else:
            sec['cat']=b['cat']; sec['names']=[a['n'] if a else '' for a in C[b['cat']]]
            src=next((a['s'] for a in C[b['cat']] if a),None); sec['ramp']='blue' if (src in BLUE or b['cat'] in REPAINT) else 'grey'
        secs_out.append(sec)
    layout[key]=dict(name=name,w=W,h=H,sections=secs_out)
    img=normalise_greys(img,secs_out)
    img=lit_edges(img,secs_out)
    img=lens_alpha(img,secs_out)
    img.save(f'out/{key}.png'); images[key]=img
    print(key,W,H,[(s.get('cat') or 'sets',s['cols'],s['rows'],s['cw'],s['ch']) for s in secs_out])
json.dump({'eff':{c:[list(map(int,e)) if e else None for e in L] for c,L in eff.items()},'mn':{g:list(map(int,v)) for g,v in mn.items()},'M':M},open('out/eff.json','w'))   # where every piece sits in its cell (for art tools)
# shift slots
for s in slots:
    g='mouth' if s['cat']=='mouth' else group(s['cat'])
    mx,my=mn.get(g,(M,M))
    if s.get('pair'): s['spread']+=mx-M
    else: s['x']+=mx-M
    s['y']+=my-M
SHIFT={s['id']:None for s in slots}
old=json.load(open('defaults.json'))['slots']; oldby={s['id']:s for s in old}
mig={}
for s in slots:
    o=oldby.get(s['id'])
    if o: mig[s['id']]=[(s['spread']-o['spread']) if s.get('pair') else (s['x']-o['x']), s['y']-o['y']]
# long hairstyles (they get the back hair): the style reaches below the jaw line
hy=[e[1]+a['r'][3] if a else None for e,a in zip(eff['hair'],C['hair'])]
JAW=sorted(v for v in hy if v is not None)[len([v for v in hy if v is not None])//3]
LONG=[i for i,v in enumerate(hy) if v is not None and (v>JAW+6 or C['hair'][i]['n']=='Feathered')]   # Feathered is Roddy's mullet front
GROUPMIN={cat:[mn[group(cat)][0],mn[group(cat)][1]] for cat in C if group(cat) in mn}   # for bake_sheets.py
json.dump(dict(layout=layout,defaults=dict(slots=slots,nudge={}),migrate=dict(shift=mig,nudge=ORIG_NUDGE),groupmin=GROUPMIN,margin=M,longhair=LONG),open('layout2.json','w'))
print('long hair:',LONG)
