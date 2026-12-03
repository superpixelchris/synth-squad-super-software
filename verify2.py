import json, numpy as np, copy, random
from PIL import Image
import preview as P
L=json.load(open('layout2.json')); lay=L['layout']
NS={k:Image.open(f'out/{k}.png').convert('RGBA') for k in lay}
cat2={}
for key,sh in lay.items():
    A=np.array(NS[key])[:,:,3]>0
    for s in sh['sections']:
        cats=s['cats'] if s['kind']=='cols' else [s['cat']]
        for ci,cat in enumerate(cats):
            lst=[]
            n=s['rows'] if s['kind']=='cols' else s['cols']*s['rows']
            for i in range(n):
                if s['kind']=='cols': col,row=ci,i
                else: col,row=i%s['cols'],i//s['cols']
                cx=s['x']+col*s['cw']; cy=s['y']+row*s['ch']
                sub=A[cy:cy+s['ch'],cx:cx+s['cw']]
                if not sub.any(): lst.append(None); continue
                yy,xx=np.nonzero(sub)
                lst.append(dict(n='x',s=key,r=[cx+int(xx.min()),cy+int(yy.min()),int(xx.max()-xx.min()+1),int(yy.max()-yy.min()+1)],o=[int(xx.min()),int(yy.min())],ramp=s['ramp']))
            cat2[cat]=lst
# trim trailing None for comparison counts
old=json.load(open('catalog.json')); feat=old['feature']; old['scar']=[feat[8],feat[9]]; old['feature']=[a for i,a in enumerate(feat) if i not in (8,9)]
for c,v in old.items():
    nn=[a for a in cat2.get(c,[]) if a]
    if len(nn)!=len(v) or any(a is None for a in cat2[c][:len(v)]): print('COUNT MISMATCH',c,len(v),len(nn))
# renderer on new data
SH2=NS
RAMP={}
def render_new(slots,head):
    cv=Image.new('RGBA',(80,128),(0,0,0,0))
    for sl in slots:
        a=sl['a']
        if a is None or a<0: continue
        asset=cat2[sl['cat']][a]
        x,y,w,h=asset['r']; im=P.tint(SH2[asset['s']].crop((x,y,x+w,y+h)),sl.get('color','#c0cbdc'),sl.get('tint','smart'),'skin' if asset['ramp']=='blue' else 'bottoms')
        ox,oy=asset['o']; gx,gy=(head if sl['g']=='head' else (0,0))
        if sl.get('pair'):
            ax=gx+sl['axis']; py=gy+sl['y']+oy; rx=ax+sl['spread']+ox
            cv.alpha_composite(im,(rx,py)); cv.alpha_composite(im.transpose(Image.FLIP_LEFT_RIGHT),(2*ax-rx-w,py))
        else: cv.alpha_composite(im,(gx+sl['x']+ox,gy+sl['y']+oy))
    return cv
D1=json.load(open('defaults.json')); D2=L['defaults']
def fix_mouth(slots,cat):
    for s in slots:
        if s['cat']=='mouth': s['cat']=cat; s['a']=0
bad=0; tests=0
for cat in [c for c in old if c not in ('mouth_set4','mouth_set5')]:
    for i in range(len(old[cat])):
        s1=copy.deepcopy(D1['slots']); s2=copy.deepcopy(D2['slots'])
        mc='mouth_neutral'
        if cat.startswith('mouth'): mc=cat
        fix_mouth(s1,mc); fix_mouth(s2,mc)
        if cat in ('feature','scar'):
            oi = [k for k in range(11) if k not in (8,9)][i] if cat=='feature' else (8,9)[i]
            for s in s1:
                if s['id']=='feature': s['a']=oi
            for s in s2:
                if s['id']==cat: s['a']=i
        elif cat.startswith('mouth'):
            for s in s1+s2:
                if s['cat']==cat: s['a']=i
        else:
            for s in s1+s2:
                if s['cat']==cat: s['a']=i
        r1=P.render(dict(w=80,h=128,head=[24,4],slots=s1,nudge=D1['nudge']))
        r2=render_new(s2,(24,4))
        tests+=1
        if np.array(r1).tobytes()!=np.array(r2).tobytes(): bad+=1; print('DIFF',cat,i)
print('tests',tests,'diffs',bad)
