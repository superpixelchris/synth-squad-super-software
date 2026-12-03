# idcmp.py TAGA TAGB : compares every picture of two identity sets, pixel arrays (RGBA), and the looks' descriptions
import sys, os, glob, json, numpy as np
from PIL import Image
D='/tmp/claude-0/-home-claude/23f4d53e-8966-5e7a-aae1-4b221a3000ba/scratchpad/c5/id3/'; a,b=sys.argv[1],sys.argv[2]
fa=sorted(glob.glob(D+a+'_*.png')); groups={}; diff={}
for f in fa:
    g=f.replace(D+a+'_',D+b+'_',1); n=os.path.basename(f)[len(a)+1:]
    key='rnd' if n.startswith('rnd') else 'cast '+('today' if '_orig_' in n else 'new body')+' '+n.split('_')[2]
    groups.setdefault(key,[0,0]); groups[key][0]+=1
    if not os.path.exists(g): diff[n]='missing'; groups[key][1]+=1; continue
    A=np.array(Image.open(f).convert('RGBA')); B=np.array(Image.open(g).convert('RGBA'))
    if A.shape!=B.shape or (A!=B).any():
        m=(A!=B).any(2); ys,xs=np.where(m); diff[n]=(int(m.sum()),int(ys.min())-30,int(ys.max())-30,int(xs.min())-30,int(xs.max())-30); groups[key][1]+=1
nb=len(glob.glob(D+b+'_*.png')); print(len(fa),'pictures in',a,';',nb,'in',b)
for k,(n,d) in sorted(groups.items()): print('  %-28s %4d pictures, %d differ'%(k,n,d))
for n,d in sorted(diff.items())[:int(sys.argv[3]) if len(sys.argv)>3 else 40]: print('   ',n,d)
def info(tag):
    out=[]
    for f in sorted(glob.glob(D+'log_%s_*.txt'%tag)):
        t=open(f).read(); j=json.loads(t[t.index('{'):]); out.append((os.path.basename(f).split('_',2)[2],j['errs'],j['info']))
    return out
ia,ib=info(a),info(b); print('errors:',[e for _,e,_ in ia],[e for _,e,_ in ib]); print('look descriptions equal:',[x[2] for x in ia]==[x[2] for x in ib])
looks=[l for _,_,i in ia[1:] for l in i]; ref=[l.rstrip('\n') for l in open('/home/claude/review_4f/looks.txt')]
print('80 looks as /home/claude/review_4f/looks.txt:',looks==ref, len(looks)); print('cast loaded:',ia[0][2] and len(ia[0][2]))
json.dump(diff,open(D+'diff_%s_%s.json'%(a,b),'w'))
