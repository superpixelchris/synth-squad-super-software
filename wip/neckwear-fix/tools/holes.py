import sys
from PIL import Image
import numpy as np
from scipy import ndimage
def holes(p):
    a = np.array(Image.open(p).convert('RGBA')); op = a[..., 3] > 128
    lab, n = ndimage.label(~op); border = set(np.unique(np.concatenate([lab[0], lab[-1], lab[:, 0], lab[:, -1]])))
    out = set()
    for i in range(1, n + 1):
        if i in border: continue
        ys, xs = np.nonzero(lab == i)
        if len(ys) <= 6: out |= set(zip(xs.tolist(), ys.tolist()))
    return out
for n in sys.argv[1:]:
    a, b = holes('r/main/' + n), holes('r/new/' + n); print(n, 'new holes', sorted(b - a), 'gone', sorted(a - b))
