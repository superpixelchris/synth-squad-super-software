# What differs between two body packs:  python3 cmp_pack.py old.json new.json
# Every entry that is not the pregnant body must be byte-identical; for the pregnant entries, the pieces that differ are counted by kind.
import sys, json
from collections import Counter
old, new = (json.load(open(f)) for f in sys.argv[1:3]); D = lambda x: json.dumps(x, separators=(',', ':')); bad = []
for bk in sorted(set(old) | set(new)):
    if bk not in old or bk not in new: print(bk, 'only in one pack'); bad.append(bk); continue
    same = D(old[bk]) == D(new[bk])
    if bk.split('|')[0] != 'pregnant':
        print('%-16s %s' % (bk, 'byte-identical' if same else 'DIFFERENT'))
        if not same: bad.append(bk)
        continue
    for v in old[bk]:
        o, n = old[bk][v], new[bk][v]; meta = [f for f in o if f != 'parts' and D(o[f]) != D(n.get(f))]
        res = lambda P, k: P[P[k][1:]] if isinstance(P.get(k), str) else P.get(k)
        diff = Counter(k.split(':')[0] if ':' in k else 'body' for k in set(o['parts']) | set(n['parts']) if D(res(o['parts'], k)) != D(res(n['parts'], k)))
        print('%-16s %-6s %d pieces, differ: %s%s' % (bk, v, len(n['parts']), dict(diff) or 'none', ('; fields ' + ','.join(meta)) if meta else ''))
print('NON-PREGNANT ENTRIES:', 'byte-identical' if not bad else 'FAILED ' + ','.join(bad)); sys.exit(1 if bad else 0)
