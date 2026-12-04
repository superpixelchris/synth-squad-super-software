#!/usr/bin/env python3
"""python3 flagged6.py CMP.json OUT.json SKIN: the looks with any hole/pinch/stray/line flag, as a LOOKS file for rv6.js parts 9-16 on another skin"""
import sys, json
d = json.load(open(sys.argv[1]))
tags = sorted(set('_'.join(r['n'].split('_')[:-1]) for r in d if r['diff'] and any(r.get(k) for k in ('hole', 'pinch', 'stray', 'line'))))
print(len(tags), 'flagged looks;', sum('_s0_h1' in t for t in tags), 'are skin 0 / hair 1')
json.dump({'tags': tags, 'sk': int(sys.argv[3])}, open(sys.argv[2], 'w'))
