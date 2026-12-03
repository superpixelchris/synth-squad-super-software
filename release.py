"""Rebuild everything after baking changes, and report what moved.
Saved characters keep their part positions relative to the template defaults, so they need no per-version upgrades.
Usage: python3 release.py "<what changed>"
"""
import json, subprocess, sys, shutil, os
note = sys.argv[1] if len(sys.argv) > 1 else 'template changes built into the sheets'
ROOT = os.path.dirname(os.path.abspath(__file__)); os.chdir(ROOT)
shutil.copy('layout2.json', 'layout_prev.json')
os.makedirs('dist', exist_ok=True)
DELIVERED = os.path.join(ROOT, 'dist', 'Synth Squad Super Software.html')   # the file the user holds: written here and nowhere else
for cmd in (['python3', 'build2.py'], ['python3', 'post.py'], ['python3', 'gen3.py', DELIVERED]):
    subprocess.run(cmd, check=True, stdout=subprocess.DEVNULL)
A = json.load(open('layout2.json')); B = json.load(open('layout_prev.json'))
sa = {s['id']: s for s in A['defaults']['slots']}; sb = {s['id']: s for s in B['defaults']['slots']}
print(f'rebuilt ({note}); sheets changed:', [k for k in A['layout'] if A['layout'][k] != B['layout'].get(k)],
      '; slot defaults moved:', {i: {k: (sb[i].get(k), sa[i].get(k)) for k in sa[i] if sa[i].get(k) != sb[i].get(k)} for i in sa if i in sb and sa[i] != sb[i]})
