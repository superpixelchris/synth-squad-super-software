import numpy as np, sys, json
from PIL import Image
from scipy import ndimage
def comps(f, gap=1):
    a=np.array(Image.open(f).convert('RGBA'))[:,:,3]>0
    d=ndimage.binary_dilation(a,iterations=gap) if gap else a
    lab,n=ndimage.label(d)
    out=[]
    for sl in ndimage.find_objects(lab):
        ys,xs=sl
        sub=a[ys,xs]
        if sub.sum()==0: continue
        yy,xx=np.nonzero(sub)
        out.append((xs.start+xx.min(), ys.start+yy.min(), xx.max()-xx.min()+1, yy.max()-yy.min()+1, int(sub.sum())))
    out.sort(key=lambda r:(r[0]//1, r[1]))
    return out
if __name__=='__main__':
    for f in sys.argv[1:]:
        c=comps(f, int(sys.argv[0:1] and 1))
        print(f, len(c))
        for r in sorted(c,key=lambda r:(r[1]//8,r[0])): print('  ',r)
