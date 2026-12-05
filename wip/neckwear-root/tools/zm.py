import json, sys, os
# zm.py <root> <set> name1 name2 ... : a 6x sheet, one row per name (without the view suffix): today behind | now behind | today 3/4 behind | now 3/4 behind
root, sub, names = sys.argv[1], sys.argv[2], sys.argv[3:]
spec = {'scale': 6, 'crop': [20, 20, 60, 66], 'labelw': 10, 'font': 11, 'cols': ['today behind', 'now behind', 'today 3/4 behind', 'now 3/4 behind'],
        'rows': [{'label': '', 'cells': [f'{root}/r/main/{sub}/{n}_b.png', f'{root}/r/new/{sub}/{n}_b.png', f'{root}/r/main/{sub}/{n}_qb.png', f'{root}/r/new/{sub}/{n}_qb.png']} for n in names]}
json.dump(spec, open(f'{root}/zoom.json', 'w'))
os.system(f'python3 {os.path.dirname(os.path.abspath(__file__))}/sheet.py {root}/zoom.json {root}/zoom.png')
