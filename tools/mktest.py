"""Make the test builds from a built tool: python3 tools/mktest.py [built.html]   (default: the delivered tool in dist/).
Writes tests/browser/new_test.html and new_ws.html (same file, opening in Workshop mode)."""
import sys, os
ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
s=open(sys.argv[1] if len(sys.argv) > 1 else os.path.join(ROOT, 'dist', 'Synth Squad Super Software.html')).read()
i=s.index('(() => {'); s2=s[:i]+s[i+len('(() => {'):]
j=s2.rindex('})()'); s2=s2[:j]+s2[j+4:]
OUT = os.path.join(ROOT, 'tests', 'browser'); os.makedirs(OUT, exist_ok=True)
open(os.path.join(OUT, 'new_test.html'),'w').write(s2)
open(os.path.join(OUT, 'new_ws.html'),'w').write(s2.replace("poseSnap: false, mode: 'create'","poseSnap: false, mode: 'workshop'",1))
