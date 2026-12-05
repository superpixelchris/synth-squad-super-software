# Puts mannequin/body_pack.json into template3.html (run from the repository root): python3 wip/pregnant-belly/embed.py
import os
ROOT = os.path.dirname(os.path.dirname(os.path.dirname(os.path.abspath(__file__))))
t = os.path.join(ROOT, 'template3.html'); s = open(t).read(); pk = open(os.path.join(ROOT, 'mannequin', 'body_pack.json')).read()
a = s.index('const RIG2_PACK = ') + len('const RIG2_PACK = '); b = s.index(';\nfor (const B of Object.values(RIG2_PACK))', a)
open(t, 'w').write(s[:a] + pk + s[b:]); print('embedded', len(pk), 'bytes; was', b - a)
