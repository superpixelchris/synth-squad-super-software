import json
from PIL import Image, ImageDraw, ImageFont
L=json.load(open('layout2.json'))['layout']
try: F=ImageFont.truetype('/usr/share/fonts/truetype/dejavu/DejaVuSansMono.ttf',11)
except: F=ImageFont.load_default()
for key,sh in L.items():
    im=Image.open(f'out/{key}.png').convert('RGBA'); z=4 if sh['w']<=160 else 3
    W,H=sh['w']*z,sh['h']*z
    bg=Image.new('RGBA',(W,H+16*len(sh['sections'])+30),(18,18,30,255)); d=ImageDraw.Draw(bg)
    for y in range(0,H,8*z):
        for x in range(0,W,8*z):
            if (x//(8*z)+y//(8*z))%2==0: d.rectangle([x,y,x+8*z-1,y+8*z-1],fill=(104,104,122,255))
            else: d.rectangle([x,y,x+8*z-1,y+8*z-1],fill=(84,84,100,255))
    bg.alpha_composite(im.resize((W,H),Image.NEAREST),(0,0))
    import numpy as np
    A=np.array(im)[:,:,3]>0
    cols=[(255,79,154),(79,160,255),(60,190,90),(255,160,40),(160,90,255),(0,170,170)]
    ly=H+8
    d.text((4,ly),f"{sh['name']}  ({sh['w']}x{sh['h']} px)",fill=(255,255,255),font=F); ly+=16
    for si,s in enumerate(sh['sections']):
        c=cols[si%len(cols)]
        for row in range(s['rows']):
            for col in range(s['cols']):
                x=(s['x']+col*s['cw'])*z; y=(s['y']+row*s['ch'])*z
                empty=not A[s['y']+row*s['ch']:s['y']+(row+1)*s['ch'], s['x']+col*s['cw']:s['x']+(col+1)*s['cw']].any()
                d.rectangle([x,y,x+s['cw']*z-1,y+s['ch']*z-1],outline=c,width=1)
                if empty:
                    d.line([x+3,y+3,x+s['cw']*z-4,y+s['ch']*z-4],fill=c+(90,))
        d.rectangle([s['x']*z,s['y']*z,(s['x']+s['cols']*s['cw'])*z-1,(s['y']+s['rows']*s['ch'])*z-1],outline=c,width=2)
        d.text((4,ly),f"■ {s['label']}  cell {s['cw']}x{s['ch']}",fill=c,font=F); ly+=16
    bg.save(f'out/guide_{key}.png')
print('ok')
