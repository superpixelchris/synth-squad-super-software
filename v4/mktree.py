import sys, pickle
sys.path.insert(0, '/home/claude/rig/darrick'); import psb
src, dst = sys.argv[1], sys.argv[2]
W, H, L = psb.read(src)
root = {'name': 'root', 'children': [], 'visible': True}; stack = [root]
for i, l in enumerate(L):
    l['i'] = i
    if l['kind'] == 3: g = {'children': [], 'divider': i}; stack.append(g)
    elif l['kind'] in (1, 2):
        g = stack.pop(); g.update(name=l['name'], visible=l['visible'], i=i, group=True); stack[-1]['children'].append(g)
    else: stack[-1]['children'].append(l)
pickle.dump((W, H, root), open(dst, 'wb')); print(dst, W, H)
