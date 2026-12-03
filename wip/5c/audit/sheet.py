# sheet.py DIR PREFIX OUT.png [scale] [cols] : every PNG in DIR whose name starts with PREFIX, in name order, on one sheet (nearest-neighbour, grey ground, labels)
import sys, glob, os
from PIL import Image, ImageDraw
D, pre, out = sys.argv[1], sys.argv[2], sys.argv[3]; k = int(sys.argv[4]) if len(sys.argv) > 4 else 3; cols = int(sys.argv[5]) if len(sys.argv) > 5 else 8
fs = sorted(glob.glob(os.path.join(D, pre + '*.png'))); ims = [Image.open(f).convert('RGBA') for f in fs]
W = max(i.width for i in ims) * k; H = max(i.height for i in ims) * k + 12; rows = (len(ims) + cols - 1) // cols
sh = Image.new('RGB', (cols * W, rows * H), (150, 150, 158)); d = ImageDraw.Draw(sh)
for n, (f, im) in enumerate(zip(fs, ims)):
    x, y = (n % cols) * W, (n // cols) * H; bg = Image.new('RGBA', im.size, (150, 150, 158, 255)); bg.alpha_composite(im)
    sh.paste(bg.resize((im.width * k, im.height * k), Image.NEAREST).convert('RGB'), (x, y + 12)); d.text((x + 2, y), os.path.basename(f)[len(pre):-4], fill=(0, 0, 0))
sh.save(out); print(out, sh.size, len(ims))
