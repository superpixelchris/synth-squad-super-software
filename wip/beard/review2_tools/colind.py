import os, re, collections, numpy as np
from PIL import Image
S='/tmp/claude-0/-home-user-synth-squad-super-software/eaf9a1d9-0e30-5d59-b999-26ab14ee101d/scratchpad/out'
SK=[[[56,29,16],[59,31,17],[72,41,25]],[[83,40,24],[98,47,26],[119,60,38]],[[187,104,68],[195,112,72],[212,124,84]],[[212,124,84],[234,146,108],[239,158,123]],[[234,146,108],[239,158,123],[252,178,146]],[[239,158,123],[252,178,146],[255,191,165]],[[249,173,141],[255,191,165],[255,211,196]]]
LIM={'regular':46,'short':57,'teen':57,'child':71,'small':89}
CTRL=6   # control skin: shares nothing with hair 1 or 3, and none of its colours appear in skins 0-2
rx=re.compile(r'col_(\w+?)_(.+)_(regular|short|teen|child|small)_r(\d)_s(\d)h(\d)_(\d)\.png')
files=[f for f in os.listdir(S+'/br') if f.startswith('col_')]
G={}
for f in files:
    m=rx.match(f); hd,hn,sz,r,sk,hc,v=m.groups(); G[(hd,hn,sz,r,int(sk),int(hc),v)]=f
def load(B,f): return np.array(Image.open(S+'/'+B+'/'+f).convert('RGBA')).astype(int)
res={B:collections.Counter() for B in ('main','br')}; worst={B:[] for B in ('main','br')}
for (hd,hn,sz,r,sk,hc,v),f in sorted(G.items()):
    if sk==CTRL: continue
    fc=G.get((hd,hn,sz,r,CTRL,hc,v));
    if not fc: continue
    L=LIM[sz]
    for B in ('main','br'):
        a=load(B,f)[:L]; c=load(B,fc)[:L].copy()
        # map the control's skin colours to this skin, by place in the palette
        mp=np.zeros(c.shape[:2],bool); out=c.copy()
        for i in range(3):
            q=(c[:,:,0]==SK[CTRL][i][0])&(c[:,:,1]==SK[CTRL][i][1])&(c[:,:,2]==SK[CTRL][i][2])&(c[:,:,3]>127)&~mp
            out[q,:3]=SK[sk][i]; mp|=q
        shape=((a[:,:,3]>127)!=(out[:,:,3]>127)); col=((a!=out).any(2))&~shape
        res[B]['pics']+=1
        if shape.any(): res[B]['shape']+=1
        if col.any(): res[B]['colour']+=1
        if shape.any() or col.any(): worst[B].append((int(shape.sum()+col.sum()),int(shape.sum()),int(col.sum()),f))
        res[B]['shape_px']+=int(shape.sum()); res[B]['col_px']+=int(col.sum())
for B in res: print(B,dict(res[B]))
for B in worst:
    w=sorted(worst[B],reverse=True); print(B,'worst',w[:12])
    bysk=collections.Counter(re.search(r'_s(\d)h(\d)_',x[3]).group(0) for x in w); print(B,'by pair',sorted(bysk.items()))
