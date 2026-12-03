"""Pixel art round trip for single pieces.
  python3 art/art.py get cat:i [cat:i ...]   -> art/src/<cat>_<i>.txt (the piece in its cell, as text)
  python3 art/art.py put [cat:i ...]         -> edits/<cat>_<i>.png + edits.json entries for changed pieces (position kept)
Text: '.' empty, '#' dark/outline (64), 'm' mid (144), 'L' light (224); other colours are listed in the header as  X=r,g,b,a."""
import sys, json, os, numpy as np
from PIL import Image
ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__))); os.chdir(ROOT)
SRC = 'art/src'; os.makedirs(SRC, exist_ok=True)
GREY = {64: '#', 144: 'm', 224: 'L'}; INV = {'#': (64, 64, 64, 255), 'm': (144, 144, 144, 255), 'L': (224, 224, 224, 255), '.': (0, 0, 0, 0)}
def layout():
    return json.load(open('layout2.json'))['layout'] if os.path.exists('layout2.json') else None
def cell(cat, i):
    for key, sh in json.load(open('layout2.json'))['layout'].items():
        for s in sh['sections']:
            if s.get('cat') == cat:
                cx = s['x'] + (i % s['cols']) * s['cw']; cy = s['y'] + (i // s['cols']) * s['ch']
                return key, cx, cy, s['cw'], s['ch']
    raise SystemExit(f'no section for {cat}')
def get(cat, i):
    key, cx, cy, cw, ch = cell(cat, i); a = np.array(Image.open(f'out/{key}.png').convert('RGBA'))[cy:cy + ch, cx:cx + cw]
    pal = {}; extra = {}; letters = iter('ABCDEFGHIJKNOPQRSTUVWXYZabcdefghijknopqrstuvwxyz0123456789')
    rows = []
    for y in range(ch):
        r = ''
        for x in range(cw):
            p = tuple(int(v) for v in a[y, x])
            if p[3] == 0: r += '.'; continue
            if p[0] == p[1] == p[2] and p[3] == 255 and p[0] in GREY: r += GREY[p[0]]; continue
            if p not in pal: pal[p] = next(letters); extra[pal[p]] = p
            r += pal[p]
        rows.append(r)
    names = json.load(open('edits.json')).get(cat, {}).get(str(i), {}).get('n')
    with open(f'{SRC}/{cat}_{i}.txt', 'w') as f:
        f.write(f'# {cat} {i} cell {cw}x{ch}\n')
        for k, v in extra.items(): f.write(f'{k}={",".join(map(str, v))}\n')
        f.write('\n'.join(rows) + '\n')
    np.save(f'{SRC}/.{cat}_{i}.npy', a)
    eff = json.load(open('out/eff.json'))['eff'].get(cat) or []
    json.dump(eff[i] if i < len(eff) else None, open(f'{SRC}/.{cat}_{i}.e', 'w'))
def read(path):
    pal = dict(INV); rows = []
    for ln in open(path).read().splitlines():
        if ln.startswith('# '): continue
        if len(ln) > 1 and ln[1] == '=' and ',' in ln: pal[ln[0]] = tuple(map(int, ln[2:].split(','))); continue
        if ln.strip(): rows.append(ln)
    W = max(len(r) for r in rows); a = np.zeros((len(rows), W, 4), np.uint8)
    for y, r in enumerate(rows):
        for x, c in enumerate(r): a[y, x] = pal[c]
    return a
def put(cat, i):
    a = read(f'{SRC}/{cat}_{i}.txt'); old = np.load(f'{SRC}/.{cat}_{i}.npy')
    if old.shape == a.shape and (old == a).all(): return False
    E = json.load(open('edits.json')); e0 = json.load(open(f'{SRC}/.{cat}_{i}.e'))
    def bb(x):
        ys, xs = np.nonzero(x[..., 3] > 0); return int(xs.min()), int(ys.min()), int(xs.max()) + 1, int(ys.max()) + 1
    ob = bb(old); nb = bb(a)
    e = [e0[0] + nb[0] - ob[0], e0[1] + nb[1] - ob[1]]
    Image.fromarray(a[nb[1]:nb[3], nb[0]:nb[2]]).save(f'edits/{cat}_{i}.png')
    ent = E.setdefault(cat, {}).get(str(i), {}); n = ent.get('n')
    if not n:
        nm = json.load(open('layout2.json'))['layout']; n = next((s['names'][i] for sh in nm.values() for s in sh['sections'] if s.get('cat') == cat and 'names' in s and i < len(s['names'])), f'{cat} {i+1}')
    E[cat][str(i)] = {'file': f'edits/{cat}_{i}.png', 'e': e, 'n': n}
    json.dump(E, open('edits.json', 'w'), indent=1)
    np.save(f'{SRC}/.{cat}_{i}.npy', a); json.dump(e, open(f'{SRC}/.{cat}_{i}.e', 'w'))   # (the next put is relative to this one)
    return True
if __name__ == '__main__':
    cmd = sys.argv[1]; items = sys.argv[2:]
    if cmd == 'get':
        for it in items: c, i = it.rsplit(':', 1); get(c, int(i)); print('got', it)
    elif cmd == 'put':
        if not items: items = [f[:-4].rsplit('_', 1)[0] + ':' + f[:-4].rsplit('_', 1)[1] for f in os.listdir(SRC) if f.endswith('.txt')]
        for it in items: c, i = it.rsplit(':', 1); print(it, 'written' if put(c, int(i)) else 'unchanged')
