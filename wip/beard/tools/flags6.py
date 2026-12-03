#!/usr/bin/env python3
"""python3 flags6.py CMP.json [key ...]: list the pictures cmp5.py flagged (holes, slit, sever, vgap by default), with their first pixels"""
import sys, json
res = json.load(open(sys.argv[1])); keys = sys.argv[2:] or ['holes', 'slit', 'sever', 'vgap']
for k in keys:
    fl = [r for r in res if r.get(k)]
    print(f'== {k}: {len(fl)} pictures, {sum(r[k] for r in fl)} px')
    for r in fl: print('  ', r['n'], r[k], r.get(k[:-1] + '_px' if k == 'holes' else k + '_px', r.get('hole_px'))[:6])
