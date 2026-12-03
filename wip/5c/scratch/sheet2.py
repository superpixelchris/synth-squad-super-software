import sys
from PIL import Image
out,Z,cols=sys.argv[1],int(sys.argv[2]),int(sys.argv[3]); box=tuple(int(x) for x in sys.argv[4].split(',')); fs=sys.argv[5:]
ims=[Image.open(f).convert('RGBA').crop(box) for f in fs]; w,h=ims[0].size; rows=(len(ims)+cols-1)//cols; S=Image.new('RGBA',(cols*w*Z,rows*h*Z),(207,214,223,255))
for i,im in enumerate(ims): S.alpha_composite(im.resize((w*Z,h*Z),Image.NEAREST),((i%cols)*w*Z,(i//cols)*h*Z))
S.save(out)
