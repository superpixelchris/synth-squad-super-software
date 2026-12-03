import json,base64,io,sys
from PIL import Image
import numpy as np
from scipy import ndimage
for i,u in enumerate(json.load(open(sys.argv[1]+'.json'))):
    a=np.array(Image.open(io.BytesIO(base64.b64decode(u.split(',')[1]))).convert('RGBA'))[...,3]>0
    h=ndimage.binary_fill_holes(a)&~a; print(i, [(int(x),int(y)) for y,x in zip(*np.nonzero(h))])
