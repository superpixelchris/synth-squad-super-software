"""Modular top cells (tops_modular.png, 80x128 cells, 10 per row) as text.
  python3 art/mt.py get N [N..]  -> art/mt/cell_N.txt   ('.' empty, '#'=64, 'm'=144, 'L'=224, other colours as letters in the header)
  python3 art/mt.py put N [N..]  -> writes the cells back into tops_modular.png (a .bak is kept once)"""
import sys, os, shutil, numpy as np
from PIL import Image
ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__))); os.chdir(ROOT)
P = 'tops_modular.png'; D = 'art/mt'; os.makedirs(D, exist_ok=True)
GREY = {64: '#', 144: 'm', 224: 'L'}; INV = {'#': (64, 64, 64, 255), 'm': (144, 144, 144, 255), 'L': (224, 224, 224, 255), '.': (0, 0, 0, 0)}
def box(n): return (n % 10) * 80, (n // 10) * 128
def get(n):
    a = np.array(Image.open(P).convert('RGBA')); x, y = box(n); c = a[y:y + 128, x:x + 80]
    pal = {}; letters = iter('ABCDEFGHIJKNOPQRSTUVWXYZabcdefghijknopqrstuvwxyz0123456789'); rows = []
    for yy in range(128):
        r = ''
        for xx in range(80):
            p = tuple(int(v) for v in c[yy, xx])
            if p[3] == 0: r += '.'; continue
            if p[0] == p[1] == p[2] and p[3] == 255 and p[0] in GREY: r += GREY[p[0]]; continue
            if p not in pal: pal[p] = next(letters)
            r += pal[p]
        rows.append(r)
    with open(f'{D}/cell_{n}.txt', 'w') as f:
        f.write(f'# cell {n}\n'); [f.write(f'{v}={",".join(map(str, k))}\n') for k, v in pal.items()]; f.write('\n'.join(rows) + '\n')
def put(n):
    pal = dict(INV); rows = []
    for ln in open(f'{D}/cell_{n}.txt').read().splitlines():
        if ln.startswith('# '): continue
        if len(ln) > 1 and ln[1] == '=' and ',' in ln: pal[ln[0]] = tuple(map(int, ln[2:].split(','))); continue
        rows.append(ln)
    rows = rows[:128]; c = np.zeros((128, 80, 4), np.uint8)
    for y, r in enumerate(rows):
        for x, ch in enumerate(r[:80]): c[y, x] = pal[ch]
    if not os.path.exists(P + '.bak'): shutil.copy(P, P + '.bak')
    a = np.array(Image.open(P).convert('RGBA')); x, y = box(n); a[y:y + 128, x:x + 80] = c; Image.fromarray(a).save(P)
if __name__ == '__main__':
    f = get if sys.argv[1] == 'get' else put
    for n in sys.argv[2:]: f(int(n))
