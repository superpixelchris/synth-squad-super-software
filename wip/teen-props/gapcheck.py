# Reads the output of measure.js and checks the rule on the adult bodies:
#   on the new body, at every height, build and view, a hand-held prop sits against the hand exactly as it does
#   on today's Regular body of the same build in the same view (the placement the template was drawn for);
#   a prop on a hip socket sits on the same row against the hand as on today's Regular body.
# Usage: python3 wip/teen-props/gapcheck.py measure_output.txt
import sys
rows = [l.split() for l in open(sys.argv[1]) if l.startswith(('new ', 'old '))]
ref = {}; bad = 0; n = 0; oldshort = set()
for r in rows:
    rig, body, size, prop, view, sock = r[:6]; gap = (int(r[-2]), int(r[-1]))
    if rig == 'old' and size == 'regular': ref[(body, prop, view)] = gap
for r in rows:
    rig, body, size, prop, view, sock = r[:6]; gap = (int(r[-2]), int(r[-1]))
    if size in ('child', 'small'): continue
    want = ref[(body, prop, view)]
    if rig == 'old':
        if gap != want: oldshort.add((size, gap[1] - want[1]))
        continue
    n += 1
    ok = gap == want if sock.startswith('hand') else gap[1] == want[1]
    if not ok: bad += 1; print('DIFFERS', ' '.join(r[:6]), 'gap', gap, 'today regular', want)
print('new adult bodies: %d placements checked, %d differ from today\'s Regular body' % (n, bad))
print('today\'s body, rows off at (size, rows):', sorted(oldshort))
