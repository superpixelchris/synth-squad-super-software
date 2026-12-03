import os
import json, numpy as np
from PIL import Image
new=json.load(open('layout2.json')); v3=json.load(open('layout_v3.json'))
old={s['id']:s for s in v3['defaults']['slots']}
def pos(s): return (s['spread'] if s.get('pair') else s['x'], s['y'])
for s in new['defaults']['slots']:
    if s['id'] not in old: continue               # parts added later keep their own settings
    o=old[s['id']]; keep={k:s[k] for k in ('x','y','spread','axis')}
    s.clear(); s.update(o); s.update(keep)
    if s['g']=='body': s['y']+=7
# ---- split the mirrored ear pair into a back (right) ear and a front (left) ear ----
slots=new['defaults']['slots']; i=[s['id'] for s in slots].index('ear'); ear=slots[i]
sh=new['layout']['head']; sec=[x for x in sh['sections'] if x.get('cat')=='ear'][0]
A=np.array(Image.open('out/head.png').convert('RGBA'))[sec['y']:sec['y']+sec['ch'],sec['x']:sec['x']+sec['cw'],3]>0
ys,xs=np.nonzero(A); ox,oy=int(xs.min()),int(ys.min()); w=int(xs.max()-xs.min()+1)
# old pair: right copy at head + axis + spread + ox ; left copy mirrored about the axis
rx=ear['axis']+ear['spread']+ox; lx=2*ear['axis']-rx-w
common={k:v for k,v in ear.items() if k not in ('id','name','pair','axis','spread','x','swap')}
earR=dict(common,id='earR',name='Ear (right, behind)',pair=False,axis=0,spread=0,x=rx-1-ox,flip=False)
earL=dict(common,id='earL',name='Ear (left, front)',pair=False,axis=0,spread=0,x=lx+1-ox,flip=True)
slots[i]=earR
slots.insert([s['id'] for s in slots].index('head')+1,earL)
# ---- body alignment pass ----
S={s['id']:s for s in slots}
S['hood']['x']-=4; S['hood']['y']-=2                  # hood rests behind the neck on the back shoulder
S['shoe'].update(mirror=False, gap=11, swap=True)     # both feet face right, one under each leg
for k,c in {"calves": "#284bbb", "thighs": "#284bbb", "hips": "#284bbb", "skirt": "#9169e7", "usleeve": "#e83f41", "lsleeve": "#e83f41", "top": "#e83f41", "hood": "#e83f41", "pupils": "#1899bf", "mouth": "#d74e78", "hat": "#fcfaf3", "neckwear": "#fcfaf3", "shoe": "#fcfaf3"}.items(): S[k]['color']=c   # Dreamland Pop defaults
# arms tucked into the torso, forearms/hands and lower legs raised
for i in ('uarm','larm','hand','usleeve','lsleeve'): S[i]['spread']-=2
for i in ('larm','hand','lsleeve'): S[i]['y']-=3
S['tattoo']['x']-=2
# a second tattoo on the other arm: its own design, placed as the first one's mirror image (drawPuppet mirrors it)
if 'tattoo2' not in S:
    t2=dict(S['tattoo'],id='tattoo2',name='Tattoo (other arm)',a=-1,mirror_of='tattoo')
    slots.insert([s['id'] for s in slots].index('tattoo')+1,t2); S['tattoo2']=t2
for i in ('calves','shoe'): S[i]['y']-=3
S['shoe']['spread']-=1                                  # feet follow the legs inward
# master layer groups: each sits just above its front-most child in the Parts list
GROUPS=[('trousers','Lower body clothes','lower',['hips','thighs','calves','skirt'],'body'),
        ('upper','Upper body clothes','upper',['top','hood','usleeve','lsleeve','jacket','mantle','cape'],'body'),
        ('accessories','Headwear, neckwear & accessories','acc',['hat','glasses','neckwear','nosering','earring'],'head'),
        ('face','Facial features','face',['lids','nose','mouth','lips','feature','scar','whites','pupils'],'head'),
        ('hairgroup','Hair & facial hair','hair',['hair','hairback','brows','mustache','beard'],'head')]
slots[:]=[s for s in slots if s.get('role')!='group']
for gid,name,kind,children,g in GROUPS:
    ids=[s['id'] for s in slots]; front=max(ids.index(c) for c in children)
    slots.insert(front+1,dict(id=gid,name=name,role='group',kind=kind,children=children,cat='',g=g,a=0,color='#ffffff',tint='none',
        strength=1,vis=True,link=None,linked=False,pair=False,x=0,y=0,axis=0,spread=0,tone=5))
# part position changes made in the tool ("this part" drags saved to the template), built into the defaults
PF=json.load(open('partfix.json')) if os.path.exists('partfix.json') else {}
for s in slots:
    d=PF.get(s['id'])
    if d:
        if s.get('pair'): s['spread']+=d[0]
        else: s['x']+=d[0]
        s['y']+=d[1]
S={s['id']:s for s in slots}
new['shorts']=[1,4,6]
# ---- migration shift maps: every older layout maps straight to this one ----
new['migrate']={}                                    # saved puppets store part positions relative to these defaults: no per-version upgrades
new['absorbed']=json.load(open('absorbed.json'))   # builds whose variant fixes are baked into the sheets
# lips follow the skin tone (mouth linked to the skin group like the nose and lids)
for s in new['defaults']['slots']:
    if s['id']=='pupils': s.update(tint='none')   # pupils keep the colours they are drawn in
    if s['id']=='mouth': s.update(link='skin',linked=True,tint='tone',tone=5,color='#fcb292',lips=False,lipColor='#e83f41')
json.dump(new,open('layout2.json','w'))
print('ears: R x',earR['x'],'L x',earL['x'],'y',ear['y'],)
