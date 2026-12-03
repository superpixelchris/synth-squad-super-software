# zoom.py out.png Z y0 y1 files... : rows y0..y1 of each 80x128 render side by side at Z
import sys
from PIL import Image
out,Z,y0,y1=sys.argv[1],int(sys.argv[2]),int(sys.argv[3]),int(sys.argv[4]); fs=sys.argv[5:]
x0,x1=14,66; S=Image.new('RGBA',(len(fs)*(x1-x0)*Z,(y1-y0)*Z),(207,214,223,255))
for i,f in enumerate(fs): S.alpha_composite(Image.open(f).convert('RGBA').crop((x0,y0,x1,y1)).resize(((x1-x0)*Z,(y1-y0)*Z),Image.NEAREST),(i*(x1-x0)*Z,0))
S.save(out)
