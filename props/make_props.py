"""Starter props (held items etc.), drawn in the three greys + a few fixed colours.
Writes edits/prop_N.png and the prop entries in edits.json, and prints each prop's grip point (cell coords)."""
import json
from PIL import Image
L,M,D=(224,224,224),(144,144,144),(64,64,64)
FIX={'S':(96,200,176),'H':(184,236,222),'W':(244,241,232),'G':(224,184,74),'g':(160,124,40),'K':(200,204,212),'k':(118,122,130),'B':(40,40,52)}
P={'L':L,'M':M,'D':D}
# name, socket, behind-the-hand, grip (x,y in the art), art
PROPS=[
 ('Mug','handR',False,(3,4),[
  '.DDDDDD...',
  'DLLLLLLD..',
  'DLLLLLMDDD',
  'DLLLLLMD.D',
  'DLLLLLMD.D',
  'DLLLLLMDDD',
  'DMLLLMMD..',
  '.DDDDDD...']),
 ('Coffee','handR',False,(3,5),[
  '.DDDD.',
  'DMMMMD',
  'DDDDDD',
  'DLLLLD',
  'DLLLLD',
  'DMMMMD',
  'DMMMMD',
  'DLLLLD',
  '.DLLD.',
  '.DDDD.']),
 ('Phone','handR',False,(2,5),[
  'DDDDD',
  'DHSSD',
  'DSHSD',
  'DSSSD',
  'DSSSD',
  'DSSSD',
  'DSSSD',
  'DMMMD',
  'DDDDD']),
 ('Book','handR',False,(4,6),[
  'DDDDDDDD',
  'DMLLLLLD',
  'DMLLLLLD',
  'DMLDDDLD',
  'DMLLLLLD',
  'DMLDDLLD',
  'DMLLLLLD',
  'DMLLLLLD',
  'DMWWWWWD',
  'DDDDDDDD']),
 ('Briefcase','handR',True,(7,1),[
  '....DDDDDD....',
  '....D....D....',
  'DDDDDDDDDDDDDD',
  'DLLLLLLLLLLLLD',
  'DLLLLLLLLLLLLD',
  'DMMMMMGGMMMMMD',
  'DLLLLLggLLLLLD',
  'DLLLLLLLLLLLLD',
  'DLLLLLLLLLLLLD',
  'DMMMMMMMMMMMMD',
  'DDDDDDDDDDDDDD']),
 ('Shopping bag','handR',True,(5,1),[
  '..DDDDDD..',
  '..D....D..',
  '..D....D..',
  'DDDDDDDDDD',
  'DLLLLLLLLD',
  'DLLLLLLLLD',
  'DLLMMMMLLD',
  'DLLMLLLLLD',
  'DLLMMMMLLD',
  'DLLLLLMLLD',
  'DLLMMMMLLD',
  'DLLLLLLLLD',
  'DMMMMMMMMD',
  'DDDDDDDDDD']),
 ('Keys','hipR',False,(2,0),[
  '.DDD.',
  'D...D',
  'D...D',
  '.DDD.',
  '..K..',
  '.KKk.',
  '.Kk..',
  '.KKK.',
  '.Kk..',
  '.KKk.',
  '..k..']),
]
G=12
E=json.load(open('edits.json')); E['prop']={}
out={}
for i,(n,sock,behind,(gx,gy),art) in enumerate(PROPS):
    w=max(len(r) for r in art); h=len(art); im=Image.new('RGBA',(w,h),(0,0,0,0))
    for y,r in enumerate(art):
        for x,ch in enumerate(r):
            if ch=='.': continue
            c=P.get(ch) or FIX[ch]; im.putpixel((x,y),c+(255,))
    f=f'edits/prop_{i}.png'; im.save(f)
    E['prop'][str(i)]={'file':f,'e':[G-gx,G-gy],'n':n}
    out[n]=dict(socket=sock,behind=behind,g=[gx,gy])
json.dump(E,open('edits.json','w'))
mx=min(v['e'][0] for v in E['prop'].values()); my=min(v['e'][1] for v in E['prop'].values())
cg=[G-mx+1,G-my+1]
print(json.dumps({n:dict(socket=v['socket'],grip=cg,**({'behind':True} if v['behind'] else {})) for n,v in out.items()}))
