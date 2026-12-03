#!/usr/bin/env python3
"""python3 newflags6.py OLD.json NEW.json key [key ...]: pictures NEW flags for a key that OLD did not (both cmp5.py results against the same main), grouped by family"""
import sys, json, collections
old = {r['n']: r for r in json.load(open(sys.argv[1]))}; new = json.load(open(sys.argv[2]))
for k in sys.argv[3:]:
    fl = [r for r in new if r.get(k) and not old.get(r['n'], {}).get(k)]
    print(f'== {k}: {len(fl)} pictures newly flagged ({sum(1 for r in new if r.get(k))} in all)')
    fam = collections.Counter('_'.join(r['n'].split('_')[:2]) for r in fl)
    print('  ', dict(fam.most_common(20)))
    for r in fl[:12]: print('  ', r['n'], r[k], r.get(('hole' if k == 'holes' else k) + '_px', [])[:5])
