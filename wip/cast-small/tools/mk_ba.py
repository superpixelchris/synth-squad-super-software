#!/usr/bin/env python3
"""The findings sheet: python3 mk_ba.py BEFORE_DIR AFTER_DIR OUT.png   (the two folders are render.sh outputs of the 5g build and of this branch's build)
One row per finding: original / today's body | 5g (new body) | now (new body), at 6x."""
import sys, json, os, subprocess, tempfile
A, B, out = sys.argv[1:4]
F = [("D3a  Roddy, behind: the tee strip beside the jacket.  NOT CHANGED, a decision for Chris", [18, 38, 62, 86], 'cast/cast_Roddy', 'b'),
     ("D3b  Roddy, 3/4 behind: skin beside the jacket at the waist.  NOT CHANGED, a decision for Chris", [18, 38, 62, 86], 'cast/cast_Roddy', 'qb'),
     ("D7  Roddy, 3/4 behind: the neck is wider than the tee's neckband.  NOT CHANGED, a decision for Chris", [28, 30, 52, 48], 'cast/cast_Roddy', 'qb'),
     ("D4a  Random look 5, 3/4 front: spur at the far shoulder.  FIXED", [34, 46, 62, 62], 'rnd/rn_5', 'q'),
     ("D4a  Random look 5, 3/4 behind: the same spur.  FIXED", [18, 46, 46, 62], 'rnd/rn_5', 'qb'),
     ("D4b  Random look 13, 3/4 front: spur past the vest.  FIXED", [34, 36, 62, 52], 'rnd/rn_13', 'q'),
     ("D4c  Random look 13, 3/4 behind: the top in the vest's armholes, as on today's body.  Not a defect", [16, 36, 64, 52], 'rnd/rn_13', 'qb'),
     ("D5  Random look 9, 3/4 behind: far shoe and ankle.  Follows two earlier decisions", [22, 104, 60, 120], 'rnd/rn_9', 'qb'),
     ("D6a  Darrick, 3/4 front: the cape seen under the arch of the shoe.  Follows an earlier decision", [26, 104, 48, 120], 'cast/cast_Darrick', 'q'),
     ("D6b  Darrick, 3/4 behind: the heel 2 px further under the cape.  Follows an earlier decision", [36, 104, 58, 120], 'cast/cast_Darrick', 'qb'),
     ("D8  Sophia, 3/4 front: a hair tip beside the far arm.  Follows an earlier decision", [40, 34, 62, 56], 'cast/cast_Sophia', 'q'),
     ("D9  Sophia, front: the outline along the bare shoulder.  NOT CHANGED, a decision for Chris", [18, 34, 62, 52], 'cast/cast_Sophia', 'f')]
spec = {"cols": ["original / today's body", "5g (new body)", "now (new body)"],
        "rows": [{"title": t, "box": bx, "imgs": [os.path.join(A, p + '_o_' + v + '.png'), os.path.join(A, p + '_n_' + v + '.png'), os.path.join(B, p + '_n_' + v + '.png')]} for t, bx, p, v in F]}
f = tempfile.NamedTemporaryFile('w', suffix='.json', delete=False); json.dump(spec, f); f.close()
subprocess.run([sys.executable, os.path.join(os.path.dirname(os.path.abspath(__file__)), 'ba.py'), f.name, out, '6']); os.unlink(f.name)
