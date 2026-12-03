# sheet.py out.png Z cols file... : a contact sheet of 80x128 renders, cropped to rows y0.., scaled Z
import sys
from PIL import Image
out,Z,cols=sys.argv[1],int(sys.argv[2]),int(sys.argv[3]); fs=sys.argv[4:]
ims=[Image.open(f).convert('RGBA') for f in fs]; w,h=ims[0].size; y0=int(__import__('os').environ.get('Y0','30'))
rows=(len(ims)+cols-1)//cols; S=Image.new('RGBA',(cols*w*Z,rows*(h-y0)*Z),(207,214,223,255))
for i,im in enumerate(ims):
    S.alpha_composite(im.crop((0,y0,w,h)).resize((w*Z,(h-y0)*Z),Image.NEAREST),((i%cols)*w*Z,(i//cols)*(h-y0)*Z))
S.save(out)
