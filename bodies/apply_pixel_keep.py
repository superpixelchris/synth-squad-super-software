"""Last pipeline step before the build: put back every pixel edit baked from a template package (pixel_keep.json).
frank/run.sh rebuilds edits.json and remakes character and body pieces, which would otherwise wipe those edits."""
import json, os, shutil
os.chdir('/home/claude/rig')
K = json.load(open('pixel_keep.json')) if os.path.exists('pixel_keep.json') else {}
E = json.load(open('edits.json'))
for k, v in K.items():
    c, i = k.split(':'); E.setdefault(c, {})[i] = dict(v)
json.dump(E, open('edits.json', 'w'), indent=1)
print(f'pixel keep: {len(K)} pieces')
