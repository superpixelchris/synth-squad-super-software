# idcmp.py OUTDIR TAGA TAGB : compares every picture of two identity sets as pixel arrays (RGBA), and the logs (errors, looks)
import sys, os, glob, json, numpy as np
from PIL import Image
D=os.path.realpath(sys.argv[1])+'/'; a,b=sys.argv[2],sys.argv[3]
fa=sorted(glob.glob(D+a+'_*.png')); groups={}; diff={}
for f in fa:
    n=os.path.basename(f)[len(a)+1:]; g=D+b+'_'+n
    p=n.split('_'); key=('cast '+p[2]+' '+p[3]+' '+p[4]) if p[0]=='cast' else ('rnd today' if 'today' in n else 'rnd new body'+(' posed' if 'pose' in n else ''))
    groups.setdefault(key,[0,0]); groups[key][0]+=1
    if not os.path.exists(g): diff[n]='missing'; groups[key][1]+=1; continue
    A=np.array(Image.open(f).convert('RGBA')); B=np.array(Image.open(g).convert('RGBA'))
    if A.shape!=B.shape or (A!=B).any():
        m=(A!=B).any(2); ys,xs=np.where(m); diff[n]=(int(m.sum()),int(ys.min()),int(ys.max()),int(xs.min()),int(xs.max())); groups[key][1]+=1
print(len(fa),'pictures in',a,';',len(glob.glob(D+b+'_*.png')),'in',b)
for k,(n,d) in sorted(groups.items()): print('  %-32s %4d pictures, %d differ'%(k,n,d))
for n,d in sorted(diff.items()): print('   ',n,d)
def logs(t):
    out=[]
    for f in sorted(glob.glob(D+'log_%s_*.txt'%t)):
        s=open(f).read(); j=json.loads(s[s.index('{'):]); out.append((j['errs'],j['info']))
    return out
la,lb=logs(a),logs(b)
print('errors:',a,[e for e,_ in la],b,[e for e,_ in lb]); print('look descriptions equal:',[i for _,i in la]==[i for _,i in lb],'; looks:',sum(len(i) for _,i in la[1:]))
print('cast:',la[0][1] if la else None)
