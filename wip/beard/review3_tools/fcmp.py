# fcmp.py tag : for focus renders, per skin tone: alpha shape vs the look's own render, in main and branch; and main vs branch per tone
import sys, os, glob, numpy as np
from PIL import Image
R = os.path.dirname(os.path.abspath(__file__)) + '/..'
tag = sys.argv[1]
ld = lambda d, n: np.asarray(Image.open(f'{R}/{d}/{n}').convert('RGBA')).astype(int)
for v in (3, 4):
    own_m, own_b = ld('fmain', f'{tag}_own_{v}.png'), ld('fbr', f'{tag}_own_{v}.png')
    chk = ld('br', f'rnd{tag[1:]}_{v}.png') if os.path.exists(f'{R}/br/rnd{tag[1:]}_{v}.png') else None
    print(tag, 'view', v, 'own reproduces r3 render:', None if chk is None else not (chk != own_b).any())
    for f in sorted(glob.glob(f'{R}/fbr/{tag}_s*_{v}.png')):
        n = os.path.basename(f); m, b = ld('fmain', n), ld('fbr', n)
        sm = int(((m[..., 3] > 127) != (own_m[..., 3] > 127)).sum()); sb = int(((b[..., 3] > 127) != (own_b[..., 3] > 127)).sum())
        mb = (m != b).any(2); ys = np.nonzero(mb)[0]
        print('  ', n, 'shape vs own: main', sm, 'branch', sb, '| main!=branch px', int(mb.sum()), (ys.min(), ys.max()) if len(ys) else '')
