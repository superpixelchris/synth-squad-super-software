#!/usr/bin/env python3
"""Before/after table from two metrics.json files (wip/cast-5g/tools/metrics.py): python3 mtable.py BEFORE.json AFTER.json [Name ...]
Per character and view, the new body against the original picture: silhouette difference (pixels drawn where the original is clear plus pixels
the original draws that are left clear), whole figure and legs+feet only; and pixels of another colour, legs+feet."""
import sys, json
a, b = json.load(open(sys.argv[1])), json.load(open(sys.argv[2])); names = sys.argv[3:] or ['Lauren', 'Sophia']
VN = {'q': '3/4 front', 'f': 'front', 'qb': '3/4 behind', 'b': 'behind'}
print('| Character | View | Silhouette, whole figure: 5g -> now | Silhouette, legs and feet: 5g -> now | Colour, legs and feet: 5g -> now |'); print('|---|---|---|---|---|')
for n in names:
    for k in VN:
        x, y = a['%s_%s_n' % (n, k)], b['%s_%s_n' % (n, k)]; lf = lambda d, i: d['legs'][i] + d['feet'][i]
        print('| %s | %s | %d -> %d | %d -> %d | %d -> %d |' % (n, VN[k], x['sil+'] + x['sil-'], y['sil+'] + y['sil-'], lf(x, 0), lf(y, 0), lf(x, 1), lf(y, 1)))
