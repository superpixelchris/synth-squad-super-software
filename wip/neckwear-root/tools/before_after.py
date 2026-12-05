import json, os, sys
from PIL import Image
# before_after.py <root> : the sheet for Chris, from <root>/r/main/show and <root>/r/new/show (cases.js part 'show') and the cast's 30 November pictures
root = sys.argv[1]; here = os.path.dirname(os.path.abspath(__file__)); repo = os.path.abspath(here + '/../../..'); out = here + '/../out'
M, N = root + '/r/main/show/', root + '/r/new/show/'; box = [20, 14, 60, 62]
kinds = [('Scarf', 'wrap'), ('Muffler', 'wrap'), ('Bandana', 'wrap'), ('Chain', 'cord'), ('Necklace', 'cord'), ('Pendant', 'cord'), ('Choker', 'cord'), ('Lanyard', 'cord'), ('Stethoscope', 'cord')]
a = {'scale': 6, 'crop': box, 'labelw': 150, 'cols': ['original drawing (front)', 'today, on a tee', 'now, on a tee', 'today, on a turtle neck', 'now, on a turtle neck'],
     'rows': [{'label': f'{k}\n({t})', 'cells': [M + f'show_{k}_Tee_f.png', M + f'show_{k}_Tee_b.png', N + f'show_{k}_Tee_b.png', M + f'show_{k}_Mockneck_b.png', N + f'show_{k}_Mockneck_b.png']} for k, t in kinds]}
ob = [240 + box[0], box[1], 240 + box[2], box[3]]; oq = [160 + box[0], box[1], 160 + box[2], box[3]]
def cast(label, who, tag, orig=True):
    o = f'{repo}/cast_originals_2026-11-30/pictures/{who}_4views_1x.png'
    return {'label': label, 'cells': [o if orig else M + f'show_{tag}_f.png', M + f'show_{tag}_b.png', N + f'show_{tag}_b.png', M + f'show_{tag}_qb.png', N + f'show_{tag}_qb.png'], 'crops': [ob if orig else None, None, None, None, None]}
b = {'scale': 6, 'crop': box, 'labelw': 150, 'cols': ['original drawing', 'today, behind', 'now, behind', 'today, 3/4 behind', 'now, 3/4 behind'],
     'rows': [cast('Charles\n(his muffler)', 'Charles', 'Charles_own'), cast('Timi\n(her lanyard)', 'Timi', 'Timi_own'),
              cast('Sophia\n+ a necklace\n(original:\nfront, today)', 'Sophia', 'Sophia_Necklace', False), cast('Sophia\n+ a lanyard\n(original:\nfront, today)', 'Sophia', 'Sophia_Lanyard', False),
              cast('Roddy\n+ a muffler\n(original:\nfront, NOW:\ntoday it sits\nwhere his\nglasses were)', 'Roddy', 'Roddy_Muffler', False)]}
b['rows'][4]['cells'][0] = N + 'show_Roddy_Muffler_f.png'
b['rows'][1]['crops'] = [[260, 24, 300, 72]] + [[20, 24, 60, 72]] * 4   # (Timi: lower, to where the cord was)
C = lambda d, v: f'{root}/r/{d}/cast/cast_Timi_0_regular_{v}.png'   # (Timi's preset is Short, where the head hides the cord; the line showed when she is set to Regular)
b['rows'][1]['label'] = 'Timi as she is\n(Short; her\nlanyard)'
b['rows'].insert(2, {'label': 'Timi set to\nRegular height\n(original: none\nwas drawn)', 'cells': [None, C('main', 'b'), C('new', 'b'), C('main', 'qb'), C('new', 'qb')]})
ims = []
for i, sp in enumerate([a, b]):
    json.dump(sp, open(f'{root}/ba{i}.json', 'w')); os.system(f'python3 {here}/sheet.py {root}/ba{i}.json {root}/ba{i}.png'); ims.append(Image.open(f'{root}/ba{i}.png'))
W = max(i.width for i in ims); H = sum(i.height for i in ims) + 10; S = Image.new('RGBA', (W, H), (86, 90, 96, 255)); y = 0
for i in ims: S.paste(i, (0, y)); y += i.height + 10
os.makedirs(out, exist_ok=True); S.save(out + '/before_after.png'); print(S.size)
