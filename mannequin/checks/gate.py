# THE GATE for regular height: the regular-height entries of ../body_pack.json must equal a reference pack byte for byte in every field the
# reference has (order, dx, jx, parts).   cd mannequin && python3 checks/gate.py [reference.json]   (default: the version last committed to git, `git show HEAD:mannequin/body_pack.json`; history: against 4h only the ankle shade pixels of the bare foot pieces differ: checks/cmp_ankle.py proves it; against 4g also the place of 'add:dressfit' in the f and q orders differs, by 4h's dress line under the arms; against 4f or earlier also the upper-sleeve pieces, by the shoulder-cap fix of 4g)
import sys,os,json,subprocess
HERE=os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
ref=json.load(open(sys.argv[1])) if len(sys.argv)>1 else json.loads(subprocess.run(['git','show','HEAD:mannequin/body_pack.json'],cwd=HERE,capture_output=True,text=True,check=True).stdout); new=json.load(open(os.path.join(HERE,'body_pack.json')))
D=lambda x:json.dumps(x,separators=(',',':')); ok=True
for bk in ref:
    if '|' in bk: continue
    same=all(D(ref[bk][v][f])==D(new[bk][v][f]) for v in ref[bk] for f in ref[bk][v]); n=sum(len(ref[bk][v]['parts']) for v in ref[bk]); ok&=same
    print('%-9s %d pieces in 4 views: %s'%(bk,n,'byte-identical' if same else 'DIFFERENT'))
print('GATE:', 'regular height byte-identical' if ok else 'FAILED'); sys.exit(0 if ok else 1)
