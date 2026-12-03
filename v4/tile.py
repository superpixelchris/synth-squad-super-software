import sys, json, base64, io
from PIL import Image
imgs=[Image.open(io.BytesIO(base64.b64decode(u.split(',')[1]))).convert('RGBA') for u in json.load(open(sys.argv[1]+'.json'))]
S=int(sys.argv[2]) if len(sys.argv)>2 else 4; w,h=imgs[0].size
c=Image.new('RGBA',(w*S*len(imgs),h*S),(84,88,104,255))
for i,im in enumerate(imgs): c.alpha_composite(im.resize((w*S,h*S),0),(i*w*S,0))
c.save(sys.argv[1])
