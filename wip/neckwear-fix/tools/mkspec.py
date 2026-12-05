import json
from PIL import Image
import subprocess
M, N = 'r/main', 'r/new'
def bq(part, stem): return [f'{M}/{part}/{stem}_b.png', f'{N}/{part}/{stem}_b.png', f'{M}/{part}/{stem}_qb.png', f'{N}/{part}/{stem}_qb.png']
rows = [["#CHARLES (his muffler, long coat)"]]
for z, zl in [('regular', 'Regular'), ('short', 'Short'), ('teen', 'Teen')]:
    for r2, bl in [(0, "today's body"), (1, 'new body')]:
        rows.append([f"Charles\n{zl}, {bl}" + ("\n(no change: the muffler\nis behind the head)" if z != 'regular' else ''), bq('cast', f'cast_Charles_{r2}_{z}')])
rows.append(["#OTHER LOOKS: a scarf, muffler or bandana where the head is wider than the neck"])
for lab, part, stem in [("Roddy, scarf,\nlong coat", 'mat2', 'm2_Roddy_Scarf_Longcoat_regular_body_1'), ("Roddy, bandana,\ndenim, pregnant", 'mat2', 'm2_Roddy_Bandana_Denim_regular_pregnant_1'),
                        ("Charles' head, bandana,\nzip-up", 'mat2', 'm2_Charles_Bandana_Zipup_regular_body_1'), ("random look: muffler,\nlong coat, pregnant", 'rnd', 'rnd_211_1'),
                        ("random look: bandana,\ndenim jacket", 'rnd', 'rnd_121_1'), ("random look: scarf", 'rnd', 'rnd_117_1')]:
    rows.append([lab, bq(part, stem)])
rows.append(["#TIMI (her lanyard): no longer measured from its front drawing, so from behind it lies on her neck, under the hijab"])
for r2, bl in [(0, "today's body"), (1, 'new body')]: rows.append([f"Timi, {bl}", bq('cast', f'cast_Timi_{r2}_regular')])
json.dump({"scale": 6, "box": [14, 20, 66, 62], "header": ["behind: today", "behind: now", "3/4 behind: today", "3/4 behind: now"], "rows": rows}, open('s1.json', 'w'))
rows = [["#RODDY with a Muffler picked by hand (his own piece is the 3D glasses)"]]
for r2, bl in [(1, 'new body'), (0, "today's body")]:
    st = f'pick_Roddy_Muffler_{r2}'
    rows.append([f"Roddy + Muffler\n{bl}", [f'{M}/pick/{st}_f.png', f'{N}/pick/{st}_f.png', f'{M}/pick/{st}_b.png', f'{N}/pick/{st}_b.png', f'{M}/pick/{st}_qb.png', f'{N}/pick/{st}_qb.png']])
json.dump({"scale": 6, "box": [14, 18, 66, 72], "header": ["front: today", "front: now", "behind: today", "behind: now", "3/4 behind: today", "3/4 behind: now"], "rows": rows}, open('s2.json', 'w'))
subprocess.run(['python3', 'h/sheet.py', 's1.json', 'ba1.png'], check=True); subprocess.run(['python3', 'h/sheet.py', 's2.json', 'ba2.png'], check=True)
a = Image.open('ba1.png'); b = Image.open('ba2.png'); W = max(a.width, b.width)
s = Image.new('RGB', (W, a.height + b.height), (27, 27, 47)); s.paste(a, (0, 0)); s.paste(b, (0, a.height)); s.save('before_after.png'); print(s.size)
