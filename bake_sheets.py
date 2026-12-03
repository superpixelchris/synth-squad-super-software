"""Bake a "sheet-edits" export from the tool into the template spritesheets.

Usage: python3 bake_sheets.py <sheet-edits.json> [--force]

For every cell that differs between the exported sheet and the current built-in sheet, the cell's
pixels become that variant's sprite (edits/<cat>_<i>.png) at the exact spot it was drawn, recorded
in edits.json. Empty cells that gained pixels become new variants; variants erased completely are
removed. The export id is added to sheets_baked.json so the tool clears the browser copy.
Then run build2.py, post.py and gen3.py as usual.
"""
import json, sys, os, io, base64
import numpy as np
from PIL import Image

def js_hash(s):            # same fingerprint as the tool's strHash()
    h = 2166136261
    for ch in s:
        h ^= ord(ch); h = (h * 16777619) & 0xffffffff
    def b36(n):
        d = '0123456789abcdefghijklmnopqrstuvwxyz'; out = ''
        while True:
            n, r = divmod(n, 36); out = d[r] + out
            if not n: return out
    return b36(h) + b36(len(s))

def bake_sheet(key, ed, base, cur_png, L, E, report, force=False):
    GM, M = L['groupmin'], L['margin']
    cur = np.array(Image.open(io.BytesIO(cur_png)).convert('RGBA'))
    base_now = js_hash('data:image/png;base64,' + base64.b64encode(cur_png).decode())
    if base != base_now and not force:
        report.append(f'SKIPPED {key}: edited on a different version of the sheet (use --force if the layout is unchanged)'); return
    if ed.shape != cur.shape:
        report.append(f'SKIPPED {key}: sheet size differs ({ed.shape[1]}x{ed.shape[0]} vs {cur.shape[1]}x{cur.shape[0]})'); return
    os.makedirs('edits', exist_ok=True)
    for sec in L['layout'][key]['sections']:
        cols_kind = sec['kind'] == 'cols'
        cats = sec['cats'] if cols_kind else [sec['cat']]
        for ci, cat in enumerate(cats):
            n = sec['rows'] if cols_kind else sec['cols'] * sec['rows']
            for i in range(n):
                col, row = (ci, i) if cols_kind else (i % sec['cols'], i // sec['cols'])
                x0, y0 = sec['x'] + col * sec['cw'], sec['y'] + row * sec['ch']
                a = ed[y0:y0 + sec['ch'], x0:x0 + sec['cw']].copy(); b = cur[y0:y0 + sec['ch'], x0:x0 + sec['cw']]
                a[a[..., 3] == 0] = 0; bb = b.copy(); bb[bb[..., 3] == 0] = 0
                if (a == bb).all(): continue
                vis = a[..., 3] > 0
                names = sec.get('names') or []
                label = names[i] if i < len(names) and names[i] else f'{cat} {i + 1}'
                if not vis.any():
                    E.setdefault(cat, {})[str(i)] = {'deleted': True}; report.append(f'{key}: {cat} #{i + 1} ({label}) erased -> removed'); continue
                ys, xs = np.nonzero(vis); u, v = int(xs.min()), int(ys.min())
                spr = Image.fromarray(a[v:ys.max() + 1, u:xs.max() + 1])
                f = f'edits/{cat}_{i}.png'; spr.save(f)
                mx, my = GM[cat]
                E.setdefault(cat, {})[str(i)] = {'file': f, 'e': [u + mx - M, v + my - M], 'n': label}
                report.append(f'{key}: {cat} #{i + 1} ({label}) {"new variant" if not b[..., 3].any() else "updated"} [{spr.width}x{spr.height}]')

def main(path, force=False):
    X = json.load(open(path)); L = json.load(open('layout2.json'))
    E = json.load(open('edits.json')) if os.path.exists('edits.json') else {}
    report = []
    for key, s in X['sheets'].items():
        cur_png = open(f'out/{key}.png', 'rb').read()
        ed = np.array(Image.open(io.BytesIO(base64.b64decode(s['data'].split(',', 1)[1]))).convert('RGBA'))
        bake_sheet(key, ed, s.get('base'), cur_png, L, E, report, force)
    json.dump(E, open('edits.json', 'w'), indent=1)
    baked = json.load(open('sheets_baked.json')) if os.path.exists('sheets_baked.json') else []
    if X.get('id') and X['id'] not in baked: baked.append(X['id'])
    json.dump(baked, open('sheets_baked.json', 'w'))
    print('\n'.join(report) or 'No changed cells found.')

if __name__ == '__main__':
    main(sys.argv[1], '--force' in sys.argv)
