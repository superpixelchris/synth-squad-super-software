"""Position fixes made in the tool to edited / imported pieces (piece_fixes.json, written by bake_changes.py), applied
after the pipeline has rebuilt edits.json, so they survive every build."""
import json, os
E = json.load(open('edits.json')); PF = json.load(open('piece_fixes.json')) if os.path.exists('piece_fixes.json') else {}; n = 0
for key, (dx, dy) in PF.items():
    cat, i = key.split(':'); v = E.get(cat, {}).get(i)
    if v and 'e' in v and not v.get('deleted'): v['e'] = [v['e'][0] + dx, v['e'][1] + dy]; n += 1
json.dump(E, open('edits.json', 'w'), indent=1); print(n, 'piece fixes applied')
