import json, numpy as np, sys
from PIL import Image
OUT=(39,33,29); BASE=(192,203,220); SHADE=(139,155,180)
C=json.load(open('catalog.json'))
def convex_hull(pts):
    pts=sorted(set(pts))
    if len(pts)<3: return pts
    cross=lambda o,a,b:(a[0]-o[0])*(b[1]-o[1])-(a[1]-o[1])*(b[0]-o[0])
    lo=[];hi=[]
    for p_ in pts:
        while len(lo)>=2 and cross(lo[-2],lo[-1],p_)<=0: lo.pop()
        lo.append(p_)
    for p_ in reversed(pts):
        while len(hi)>=2 and cross(hi[-2],hi[-1],p_)<=0: hi.pop()
        hi.append(p_)
    return lo[:-1]+hi[:-1]
def inside(h,x,y):
    if len(h)<3: return False
    s=None
    for k in range(len(h)):
        a=h[k]; b=h[(k+1)%len(h)]
        c=(b[0]-a[0])*(y-a[1])-(b[1]-a[1])*(x-a[0])
        if c==0: continue
        if s is None: s=c>0
        elif (c>0)!=s: return False
    return True
def caps(src='tops_orig.png', dst='tops.png', cx_l=25.0, cy=48.0, rx=4.3, ry=4.8, pad=7, ids=range(13), write_catalog=False):
    im=np.array(Image.open(src).convert('RGBA')); H,W=im.shape[:2]
    cat=json.loads(json.dumps(C))
    for i in ids:
        a=cat['top'][i]; x,y,w,h=a['r']; ox,oy=a['o']
        # canvas -> sheet: sprite top-left sits at canvas (40+ox, 42+oy)
        sx0=x-(40+ox); sy0=y-(42+oy)                 # add to canvas coords to get sheet coords
        X0,X1=x-pad,x+w+pad; Y0,Y1=y,y+h
        reg=im[Y0:Y1,X0:X1].copy(); T=reg[:,:,3]>0
        yy,xx=np.mgrid[Y0:Y1,X0:X1]; cxs=xx-sx0; cys=yy-sy0   # canvas coords of each pixel
        cx_r=79-cx_l
        Cm=np.zeros_like(T)
        for side,cx in ((-1,cx_l),(1,cx_r)):
            E=((cxs-cx)/rx)**2+((cys-cy)/ry)**2<=1.0
            # smooth shoulder: convex hull of the cap and the outer part of the shirt's shoulder line
            pts=[(int(px),int(py)) for py,px in zip(*np.nonzero(E))]
            zone=T&(cys<=cy)&((cxs<=33) if side<0 else (cxs>=46))
            pts+=[(int(px),int(py)) for py,px in zip(*np.nonzero(zone))]
            hull=convex_hull(pts)
            Hm=np.zeros_like(T)
            for py in range(T.shape[0]):
                for px in range(T.shape[1]):
                    if inside(hull,px,py): Hm[py,px]=True
            Cm|=E|(Hm&(cys<=cy+ry))
        U=T|Cm
        P=np.pad(U,1); B=U&~(P[:-2,1:-1]&P[2:,1:-1]&P[1:-1,:-2]&P[1:-1,2:])
        Pt=np.pad(T,1); Tb=T&~(Pt[:-2,1:-1]&Pt[2:,1:-1]&Pt[1:-1,:-2]&Pt[1:-1,2:])
        out=np.zeros_like(reg)
        isout=lambda px: tuple(px[:3])==OUT
        for r in range(U.shape[0]):
            for c in range(U.shape[1]):
                if not U[r,c]: continue
                if B[r,c]: out[r,c]=OUT+(255,); continue
                if T[r,c] and not (Tb[r,c] and Cm[r,c] and isout(reg[r,c])): out[r,c]=reg[r,c]; continue
                # new cap pixel (or old side outline swallowed by the cap): fill + rounded shading
                cx=cx_l if cxs[r,c]<40 else cx_r
                d=np.sqrt(((cxs[r,c]-cx)/rx)**2+((cys[r,c]-cy)/ry)**2)
                outer=(cxs[r,c]-cx)*(1 if cx>40 else -1)
                shade=(d>0.62 and (cys[r,c]>cy+0.5 or outer>1.2))
                out[r,c]=(SHADE if shade else BASE)+(255,)
        im[Y0:Y1,X0:X1]=out
        if write_catalog:
            nz=np.nonzero(out[:,:,3]>0); nx0=X0+int(nz[1].min()); nx1=X0+int(nz[1].max())
            a['r']=[nx0,y,nx1-nx0+1,h]; a['o']=[ox-(x-nx0),oy]
    Image.fromarray(im).save(dst)
    return cat
if __name__=='__main__':
    cat=caps(dst='tops_try.png')
