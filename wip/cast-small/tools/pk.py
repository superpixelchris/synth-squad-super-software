#!/usr/bin/env python3
"""Print pack pieces as rows: python3 pk.py <body> <view> <y0> <y1> <part> [<part> ...]   (reads mannequin/body_pack.json; body e.g. regular or 'regular|short')"""
import json, sys, os
P = json.load(open(os.path.join(os.path.dirname(os.path.abspath(__file__)), '../../../mannequin/body_pack.json')))
body, v, y0, y1 = sys.argv[1], sys.argv[2], int(sys.argv[3]), int(sys.argv[4]); V = P[body][v]
for k in sys.argv[5:]:
    if k == 'order': print(V['order']); continue
    if k == 'jx': print(V['jx'], V['dx']); continue
    if k not in V['parts']: print(k, 'none'); continue
    p = V['parts'][k]; print(v, k, p[0], p[1], p[2])
    for y in range(y0, y1):
        j = y - p[1]
        if 0 <= j < len(p[3]): print('%3d ' % y + ' ' * (p[0] - 16) + p[3][j])
