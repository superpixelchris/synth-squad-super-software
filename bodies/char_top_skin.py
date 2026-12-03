"""Character tops drawn with the neck's skin at the neckline: that skin is clothing-tinted, so it never followed the
skin tone. Take it out so the neck and collarbone parts underneath (which follow the skin tone) show instead."""
import json, numpy as np
from PIL import Image
E = json.load(open('edits.json')); n = 0
SKIN = {(0xfd, 0xb1, 0x91), (0xff, 0xc6, 0xad), (0xef, 0x9e, 0x7b), (0xf4, 0x9e, 0x76), (0xfc, 0xb2, 0x92), (0xd9, 0x7c, 0x54), (0xea, 0x92, 0x6c),
        (0xff, 0xdb, 0xcc), (0xf2, 0xc4, 0x9b), (0xfd, 0xc6, 0xad), (0xd4, 0x7c, 0x54)}
for k, v in E.get('top', {}).items():
    if 'file' not in v or v.get('deleted'): continue
    a = np.array(Image.open(v['file']).convert('RGBA')); m = np.array([[p[3] > 0 and tuple(p[:3]) in SKIN for p in row] for row in a])
    if not m.any(): continue
    a[m] = 0; f = v['file'].replace('.png', '_noskin.png'); Image.fromarray(a).save(f); v['file'] = f; n += int(m.sum())
json.dump(E, open('edits.json', 'w'), indent=1); print(n, 'skin pixels taken out of tops')
