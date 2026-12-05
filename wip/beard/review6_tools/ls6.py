#!/usr/bin/env python3
"""python3 ls6.py OUT.json [keys...]: list the flagged pictures of a cmp6 result"""
import sys, json
d = json.load(open(sys.argv[1])); keys = sys.argv[2:] or ['hole', 'pinch', 'line', 'stray']
for r in d:
    if r['diff'] and any(r.get(k) for k in keys):
        print(r['n'], r['diff'], r['rows'], {k: r[k] for k in ('hole', 'pinch', 'line', 'stray', 'bgnew', 'fgnew') if r.get(k)}, ' '.join(k + str(r.get(k + '_px')) for k in keys if r.get(k)))
