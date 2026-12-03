import sys
from PIL import Image, ImageDraw
from comp import comps
f=sys.argv[1]; gap=int(sys.argv[2]); z=int(sys.argv[3]) if len(sys.argv)>3 else 3
im=Image.open(f).convert('RGBA')
bg=Image.new('RGBA',im.size,(40,40,60,255)); bg.alpha_composite(im)
big=bg.resize((im.width*z,im.height*z),Image.NEAREST); d=ImageDraw.Draw(big)
c=comps(f,gap)
for i,(x,y,w,h,_) in enumerate(sorted(c,key=lambda r:(r[0]//24,r[1]))):
    d.rectangle([x*z,y*z,(x+w)*z-1,(y+h)*z-1],outline=(255,60,60))
    d.text((x*z+1,y*z-10),str(i),fill=(255,255,0))
big.save(f.replace('.png','_viz.png'))
print(len(c))
