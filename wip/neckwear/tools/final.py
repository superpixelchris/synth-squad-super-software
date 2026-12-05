import json, sys
from PIL import Image
R1, R2, O, S = sys.argv[1:5]
# mock-up: Charles's band as wide as the back of the head it lies on (new body)
def mock(src, dst, L, Rr):
    im = Image.open(src).convert('RGBA'); dark = im.getpixel((36, 36)); light = im.getpixel((40, 37))
    for y in range(36, 40):
        for x in range(L, Rr + 1):
            edge = y in (36, 39)
            if edge and x in (L, Rr): continue
            im.putpixel((x, y), dark if edge or x in (L, Rr) else light)
    im.save(dst)
mock(R1 + '/Charles1_own_b.png', S + '/mock_b.png', 32, 49)
mock(R1 + '/Charles1_own_qb.png', S + '/mock_qb.png', 30, 47)
rows = []
oc, orr = O + '/Charles_4views_1x.png', O + '/Roddy_4views_1x.png'
for v, vi, vn in [('f', 1, 'front'), ('qb', 2, '3/4 behind'), ('b', 3, 'behind')]:
    cells = [['original', oc, vi], ["now, today's body", '%s/Charles0_own_%s.png' % (R1, v), -1], ['now, new body', '%s/Charles1_own_%s.png' % (R1, v), -1], ['now, muffler off', '%s/Charles1_none_%s.png' % (R1, v), -1]]
    if v != 'f': cells.append(['suggested (mock-up)', '%s/mock_%s.png' % (S, v), -1])
    rows.append(['CHARLES\n%s\n(his Muffler)' % vn, cells])
for v, vi, vn in [('f', 1, 'front'), ('qb', 2, '3/4 behind'), ('b', 3, 'behind')]:
    rows.append(['RODDY\n%s\n(his own neckwear\nis the 3D glasses;\nthe Muffler is\npicked by hand)' % vn, [['original', orr, vi], ["now, today's body", '%s/Roddy0_own_%s.png' % (R1, v), -1], ['now, new body', '%s/Roddy1_own_%s.png' % (R1, v), -1],
                 ['Muffler picked, now', '%s/Roddy1_Muffler_picked_%s.png' % (R2, v), -1], ['Muffler, nudge cleared', '%s/Roddy1_Muffler_reset_%s.png' % (R2, v), -1]]])
json.dump(rows, open(S + '/final.json', 'w'))
