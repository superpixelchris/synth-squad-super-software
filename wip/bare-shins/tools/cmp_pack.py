#!/usr/bin/env python3
"""What differs between the pack of a commit and mannequin/body_pack.json:  python3 wip/bare-shins/tools/cmp_pack.py [git-ref, default HEAD] [-v]
For every entry and view: the fields that differ, and the pieces that differ (a piece stored as a pointer '=key' is followed first, so a piece that only
changed how it is stored does not count). -v prints each differing piece's rows side by side."""
import sys, os, json, subprocess, collections
REPO = os.path.abspath(os.path.join(os.path.dirname(os.path.abspath(__file__)), '..', '..', '..'))
args = [a for a in sys.argv[1:] if a != '-v']; ref = args[0] if args else 'HEAD'; V = '-v' in sys.argv
old = json.loads(subprocess.run(['git', 'show', ref + ':mannequin/body_pack.json'], cwd=REPO, capture_output=True, text=True, check=True).stdout)
new = json.load(open(os.path.join(REPO, 'mannequin', 'body_pack.json')))
D = lambda x: json.dumps(x, separators=(',', ':'))
def res(parts, k):
    p = parts.get(k)
    while isinstance(p, str): p = parts.get(p[1:])
    return p
tot = collections.Counter(); bad = 0
for bk in sorted(set(old) | set(new)):
    if bk not in old or bk not in new: print(bk, 'only in', 'old' if bk in old else 'new'); bad += 1; continue
    for v in old[bk]:
        o, n = old[bk][v], new[bk][v]; fields = [f for f in sorted(set(o) | set(n)) if f != 'parts' and D(o.get(f)) != D(n.get(f))]
        keys = sorted(set(o['parts']) | set(n['parts'])); diff = [k for k in keys if D(res(o['parts'], k)) != D(res(n['parts'], k))]
        other = [k for k in diff if not __import__('re').match(r'^(calves|foot|leg|thighs)[LR]$', k)]
        print('%-15s %-6s fields: %-10s pieces: %s' % (bk, v, ','.join(fields) or '-', ', '.join(diff) or '-') + ('   NOT A BARE LEG PIECE: ' + ', '.join(other) if other else ''))
        bad += len(fields) + len(other)
        for k in diff:
            tot[k[:-1]] += 1
            if V:
                a, b = res(o['parts'], k), res(n['parts'], k); print('   ', k, a[:3], '->', b[:3])
                y0 = min(a[1], b[1]); y1 = max(a[1] + len(a[3]), b[1] + len(b[3])); x0 = min(a[0], b[0]); x1 = max(a[0] + a[2], b[0] + b[2])
                def row(p, y):
                    r = p[3][y - p[1]] if 0 <= y - p[1] < len(p[3]) else ''
                    return ''.join((r[x - p[0]] if 0 <= x - p[0] < len(r) else '0') for x in range(x0, x1)).replace('0', '.')
                for y in range(y0, y1): print('      %3d %s  %s%s' % (y, row(a, y), row(b, y), '' if row(a, y) == row(b, y) else '  *'))
print('pieces that differ, by kind:', dict(tot))
print('RESULT:', 'only bare leg pieces differ (calves, foot, the whole leg from behind, the knee end of a thigh); every other field and piece is byte-identical' if not bad else '%d OTHER DIFFERENCES' % bad)
