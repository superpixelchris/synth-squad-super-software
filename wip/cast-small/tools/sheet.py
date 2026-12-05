#!/usr/bin/env python3
"""Quick sheet without a spec file: python3 sheet.py OUT.png SCALE "col a;col b" "title;x0,y0,x1,y1;a.png;b.png" ..."""
import sys, json, subprocess, tempfile, os
out, sc, cols, rows = sys.argv[1], sys.argv[2], sys.argv[3].split(';'), sys.argv[4:]
spec = {"cols": cols, "rows": [{"title": r.split(';')[0], "box": [int(v) for v in r.split(';')[1].split(',')], "imgs": r.split(';')[2:]} for r in rows]}
f = tempfile.NamedTemporaryFile('w', suffix='.json', delete=False); json.dump(spec, f); f.close()
subprocess.run([sys.executable, os.path.join(os.path.dirname(os.path.abspath(__file__)), 'ba.py'), f.name, out, sc]); os.unlink(f.name)
