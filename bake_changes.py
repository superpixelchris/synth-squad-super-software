"""Bake a "changes" export (File > Export all changes) into the templates.

Usage: python3 bake_changes.py <changes.json> [--force]
  - pixel edits (changed cells)  -> edits/ + edits.json   (via bake_sheets)
  - variant position fixes       -> fixes.json V (or the edited variant's position) + absorbed.json
  - changed advanced settings    -> BAKED_DEFAULTS in template3.html
  - the export id                -> sheets_baked.json (the tool then clears the browser copies)
Then run release.py.
"""
import json, sys, os, io, base64, re
import numpy as np
from PIL import Image
import bake_sheets

def keep_pixels(E, painted, report):
    """Pixel edits must outlive frank/run.sh, which rebuilds edits.json and remakes the character and body pieces.
    Each painted piece is copied to pixel_keep/ and listed in pixel_keep.json; bodies/apply_pixel_keep.py puts them
    back at the end of the pipeline. Kept pieces also take any later position fix (their spot is refreshed here)."""
    import shutil
    os.makedirs('pixel_keep', exist_ok=True)
    K = json.load(open('pixel_keep.json')) if os.path.exists('pixel_keep.json') else {}
    for c, i in painted:
        dst = f'pixel_keep/{c}_{i}.png'; shutil.copyfile(E[c][i]['file'], dst)
        K[f'{c}:{i}'] = {**E[c][i], 'file': dst}; report.append(f'kept pixels: {c} #{int(i) + 1}')
    for k, v in K.items():
        c, i = k.split(':')
        if c in E and i in E[c] and isinstance(E[c][i], dict) and 'e' in E[c][i]: v['e'] = E[c][i]['e']
    json.dump(K, open('pixel_keep.json', 'w'), indent=1)

def main(path, force=False):
    X = json.load(open(path)); assert X.get('type') == 'changes', 'not a changes file'
    report = []
    # 1) pixel edits
    E = json.load(open('edits.json')) if os.path.exists('edits.json') else {}
    L = json.load(open('layout2.json'))
    E0 = json.loads(json.dumps(E))
    for key, s in (X.get('sheets') or {}).items():
        cur_png = open(f'out/{key}.png', 'rb').read()
        cur = np.array(Image.open(io.BytesIO(cur_png)).convert('RGBA'))
        if 'whole' in s:
            ed = np.array(Image.open(io.BytesIO(base64.b64decode(s['whole'].split(',', 1)[1]))).convert('RGBA'))
        else:
            ed = cur.copy()
            for c in s.get('cells', []):
                im = np.array(Image.open(io.BytesIO(base64.b64decode(c['data'].split(',', 1)[1]))).convert('RGBA'))
                ed[c['y']:c['y'] + c['h'], c['x']:c['x'] + c['w']] = im
        bake_sheets.bake_sheet(key, ed, s.get('base'), cur_png, L, E, report, force)
    json.dump(E, open('edits.json', 'w'), indent=1)
    painted = sorted({(m.group(1), str(int(m.group(2)) - 1)) for r in report for m in [re.match(r'^\w+: (\w+) #(\d+) .*updated', r)] if m}
                     | {(c, i) for c, mm in E.items() for i, e in mm.items() if isinstance(e, dict) and e.get('file') and e != (E0.get(c) or {}).get(i)})
    # 2) variant position fixes
    F = json.load(open('fixes.json')); builds = set()
    for f in X.get('fixes') or []:
        cat, i, d = f['cat'], str(f['index']), [int(f['dx']), int(f['dy'])]
        if f.get('build'): builds.add(f['build'])
        if not d[0] and not d[1]: continue
        if re.match(r'^(top|jacket)_(thin|big|preg)$', cat):      # body versions are remade every build (bodies/seam_bodies.py): keep the fix with them
            BF = json.load(open('bodies/body_fixes.json')) if os.path.exists('bodies/body_fixes.json') else {}
            o = BF.get(f'{cat}:{i}', [0, 0]); BF[f'{cat}:{i}'] = [o[0] + d[0], o[1] + d[1]]; json.dump(BF, open('bodies/body_fixes.json', 'w'), indent=1)
        if cat in E and i in E[cat] and not E[cat][i].get('deleted') and not re.match(r'^(top|jacket)_(thin|big|preg)$', cat):
            PF = json.load(open('piece_fixes.json')) if os.path.exists('piece_fixes.json') else {}     # edits.json is rebuilt by frank/run.sh: keep the fix
            o = PF.get(f'{cat}:{i}', [0, 0]); PF[f'{cat}:{i}'] = [o[0] + d[0], o[1] + d[1]]; json.dump(PF, open('piece_fixes.json', 'w'), indent=1)
        if cat in E and i in E[cat] and not E[cat][i].get('deleted'):
            e = E[cat][i]['e']; E[cat][i]['e'] = [e[0] + d[0], e[1] + d[1]]          # edited sprite: move its recorded spot
        else:
            v = F['V'].setdefault(cat, {}); o = v.get(i, [0, 0]); v[i] = [o[0] + d[0], o[1] + d[1]]
        report.append(f'fix: {cat} #{int(i) + 1} ({f.get("name", "")}) {d[0]:+d},{d[1]:+d}')
    json.dump(F, open('fixes.json', 'w')); json.dump(E, open('edits.json', 'w'), indent=1)
    # 2b) part position changes -> partfix.json (applied to the default part positions by post.py)
    P = json.load(open('partfix.json')) if os.path.exists('partfix.json') else {}
    for x in X.get('parts') or []:
        if x.get('build'): builds.add(x['build'])
        o = P.get(x['id'], [0, 0]); P[x['id']] = [o[0] + int(x['dx']), o[1] + int(x['dy'])]
        report.append(f"part: {x.get('name', x['id'])} {int(x['dx']):+d},{int(x['dy']):+d}")
    json.dump(P, open('partfix.json', 'w'))
    # 2c) pivot adjustments -> pivots.json (built into the tool as PIVOT_BAKED)
    PV = json.load(open('pivots.json')) if os.path.exists('pivots.json') else {}
    for x in X.get('pivots') or []:
        if x.get('build'): builds.add(x['build'])
        o = PV.get(x['bone'], [0, 0]); PV[x['bone']] = [o[0] + int(x['dx']), o[1] + int(x['dy'])]
        report.append(f"pivot: {x.get('name', x['bone'])} {int(x['dx']):+d},{int(x['dy']):+d}")
    json.dump(PV, open('pivots.json', 'w'))
    # 2d) one-side moves -> sides.json (built into the tool as SIDE_BAKED)
    SD = json.load(open('sides.json')) if os.path.exists('sides.json') else {}
    for x in X.get('sides') or []:
        if x.get('build'): builds.add(x['build'])
        o = SD.get(x['key'], [0, 0]); SD[x['key']] = [o[0] + int(x['dx']), o[1] + int(x['dy'])]
        if SD[x['key']] == [0, 0]: del SD[x['key']]
        report.append(f"side: {x.get('name', x['key'])} ({x.get('side')}, {x.get('kind')}) {int(x['dx']):+d},{int(x['dy']):+d}")
    json.dump(SD, open('sides.json', 'w'))
    # 2f) template animations (new, edited or deleted) -> anims.json (built in as ANIMS_BAKED)
    AJ = json.load(open('anims.json')) if os.path.exists('anims.json') else {}
    for n, a in (X.get('anims') or {}).items():
        AJ[n] = a; report.append(f"animation: {n}" + (' (deleted)' if a and a.get('deleted') else ''))
        if X.get('build'): builds.add(X['build'])
    json.dump(AJ, open('anims.json', 'w'))
    # 2f2) template poses (new, edited or deleted) -> poses.json (built in as POSES_BAKED)
    PJ = json.load(open('poses.json')) if os.path.exists('poses.json') else {}
    for n, a in (X.get('poses') or {}).items():
        PJ[n] = a; report.append(f"pose: {n}" + (' (deleted)' if a and a.get('deleted') else ''))
        if X.get('build'): builds.add(X['build'])
    json.dump(PJ, open('poses.json', 'w'))
    # 2g) template expressions (new, edited or deleted) -> expressions.json (built in as EXPR_BAKED)
    EJ = json.load(open('expressions.json')) if os.path.exists('expressions.json') else {}
    for n, e in (X.get('expressions') or {}).items():
        EJ[n] = e; report.append(f"expression: {n}" + (' (deleted)' if e and e.get('deleted') else ''))
        if X.get('build'): builds.add(X['build'])
    json.dump(EJ, open('expressions.json', 'w'))
    # 2e) variant names (renamed or new variants from the art pack) -> names.json, used by build2.py
    NM = json.load(open('names.json')) if os.path.exists('names.json') else {}
    for cat, m in (X.get('names') or {}).items():
        for i, n in m.items():
            NM.setdefault(cat, {})[str(i)] = n; report.append(f"name: {cat} #{int(i) + 1} -> {n}")
            if X.get('build'): builds.add(X['build'])
    json.dump(NM, open('names.json', 'w'), indent=1)
    keep_pixels(E, painted, report)
    A = json.load(open('absorbed.json')); A += [b for b in sorted(builds) if b not in A]; json.dump(A, open('absorbed.json', 'w'))
    # 3) settings
    S = X.get('settings') or {}
    if S:
        t = open('template3.html').read()
        m = re.search(r'const BAKED_DEFAULTS = (\{.*?\});\n', t)
        cur = json.loads(m.group(1)); cur.update(S)
        t = t[:m.start(1)] + json.dumps(cur, separators=(',', ':')) + t[m.end(1):]
        open('template3.html', 'w').write(t)
        report.append('settings: ' + ', '.join(sorted(S)))
    # 3b) everything the tool saved before this export was in it: the tool clears those browser copies on load
    if X.get('exported'):
        import datetime
        ms = int(datetime.datetime.fromisoformat(X['exported'].replace('Z', '+00:00')).timestamp() * 1000)
        cur = json.load(open('baked_until.json')) if os.path.exists('baked_until.json') else 0
        json.dump(max(cur, ms), open('baked_until.json', 'w'))
    # 4) mark the export as built in
    B = json.load(open('sheets_baked.json')) if os.path.exists('sheets_baked.json') else []
    if X.get('id') and X['id'] not in B: B.append(X['id'])
    json.dump(B, open('sheets_baked.json', 'w'))
    print('\n'.join(report) or 'Nothing to bake.')

if __name__ == '__main__':
    main(sys.argv[1], '--force' in sys.argv)
