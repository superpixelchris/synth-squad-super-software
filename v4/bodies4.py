"""Thin, big and pregnant versions of the V4 / Sophia tops and jackets, made at the side seams (bodies/seam_bodies.py's
reshape: the middle stays exactly as drawn). Only these pieces; everything else keeps its body versions."""
import json, os, numpy as np
from PIL import Image
src = open('bodies/seam_bodies.py').read(); exec(src[:src.index('BF = json.load')])
E = json.load(open('edits.json')); n = 0
BF = json.load(open('bodies/body_fixes.json')) if os.path.exists('bodies/body_fixes.json') else {}   # position fixes made in the tool
PF = json.load(open('piece_fixes.json')) if os.path.exists('piece_fixes.json') else {}         # (a fix to the regular piece doesn't move its body versions: those have their own)
for cat in ('top', 'jacket'):
    for k, v in E.get(cat, {}).items():
        if not str(v.get('src', '')).startswith('v4/'): continue
        spr = np.array(Image.open(v['file']).convert('RGBA')); H, W = spr.shape[:2]
        for kind in ('thin', 'big', 'preg'):
            key = f'{cat}_{kind}'
            if W < 20 or H < 25: E.setdefault(key, {}).pop(k, None); continue
            new, dx, dy = reshape(spr, kind); f = f'bodies/seam/{key}_{k}.png'; Image.fromarray(new).save(f)
            E.setdefault(key, {})[k] = {'file': f, 'e': [v['e'][0] - PF.get(f'{cat}:{k}', [0, 0])[0] + dx + BF.get(f'{key}:{k}', [0, 0])[0], v['e'][1] - PF.get(f'{cat}:{k}', [0, 0])[1] + dy + BF.get(f'{key}:{k}', [0, 0])[1]], 'n': v.get('n', '')}; n += 1
json.dump(E, open('edits.json', 'w'), indent=1); print(n, 'body versions (side seams)')
