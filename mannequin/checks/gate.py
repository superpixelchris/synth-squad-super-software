# THE GATE: every entry of ../body_pack.json that the reference pack has (the adults at regular and short height, and since 5c the children) must equal the
# reference byte for byte in every field the reference has (order, dx, jx, parts, cut, head, joint, lm, piv).   cd mannequin && python3 checks/gate.py [reference.json]
# Default reference: the latest stage, 5c. History: 5c added the four child entries and left all eight adult entries byte-identical to 5b (proved against
# stages/5b_child_trunks_ankles/body_pack.json before this file was changed: python3 checks/gate.py ../stages/5b_child_trunks_ankles/body_pack.json);
# 5b differs from 4h only in the ankle shade pixels of the bare foot pieces (checks/cmp_ankle.py); 4h from 4g in the place of 'add:dressfit' in the f and q
# orders; 4g from 4f in the upper-sleeve pieces (the shoulder cap). The last line still reads 'regular height byte-identical' when the regular-height
# entries pass, as scripts expect; the line before it gives the verdict for everything.
import sys,os,json,subprocess
HERE=os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
ref=json.load(open(sys.argv[1])) if len(sys.argv)>1 else json.loads(subprocess.run(['git','show','main:mannequin/body_pack.json'],cwd=HERE,capture_output=True,text=True,check=True).stdout); new=json.load(open(os.path.join(HERE,'body_pack.json')))
D=lambda x:json.dumps(x,separators=(',',':')); ok=True; okreg=True
for bk in ref:
    same=bk in new and all(D(ref[bk][v][f])==D(new[bk][v].get(f)) for v in ref[bk] for f in ref[bk][v]); n=sum(len(ref[bk][v]['parts']) for v in ref[bk]); ok&=same
    if '|' not in bk: okreg&=same
    print('%-14s %d pieces in 4 views: %s'%(bk,n,'byte-identical' if same else 'DIFFERENT'))
extra=[k for k in new if k not in ref]
if extra: print('not in the reference (new):',', '.join(extra))
print('ALL ENTRIES OF THE REFERENCE:', 'byte-identical' if ok else 'FAILED')
print('GATE:', 'regular height byte-identical' if okreg else 'FAILED'); sys.exit(0 if ok else 1)
