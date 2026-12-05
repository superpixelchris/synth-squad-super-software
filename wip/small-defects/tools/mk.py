"""Prints an ARGS list for shots.js. Usage: python3 mk.py <set> [own]   Sets are defined below."""
import json, sys
POSES = {
 'up': {'armL_u': 150, 'armR_u': -150},                       # both arms raised
 'out': {'armL_u': 80, 'armR_u': -80},                        # arms out to the sides
 'bend': {'armL_u': 80, 'armL_f': 110, 'armR_u': -20, 'armR_f': -135, 'legL_t': 60, 'legL_c': -90, 'legR_t': -25, 'legR_c': 30},   # jpose.js
 'knee': {'legL_t': -70, 'legL_c': 80},                       # one knee raised
 'kneeR': {'legR_t': 70, 'legR_c': -80},
 'deep': {'legL_t': -40, 'legL_c': 110, 'legR_t': 40, 'legR_c': -110},   # deep knee bend
 'sit': {'legR_t': -80, 'legR_c': 80, 'legL_t': -80, 'legL_c': 80},
 'walk': {'armL_u': 25, 'armR_u': -25, 'legL_t': -25, 'legL_c': 20, 'legR_t': 25, 'legR_c': 10},
 'tilt': {'head': 12}, 'tiltm': {'head': -12},
}
CAST = ['Roddy', 'Timi', 'Sophia', 'Frank', 'Charles', 'Lauren', 'Darrick']
def S(name):
    L = []
    if name == 'timi':
        for r in (0, 1):
            for v in 'qf':
                for p in (None, 'up', 'out'): L.append(dict(tag=f'timi_{r}_{v}_{p}', who='Timi', o=dict(rig2=r), view=v, pose=POSES.get(p)))
    if name == 'castpose':
        for n in CAST:
            for r in (0, 1):
                for v in ('q', 'f', 'qb', 'b'):
                    for p in ('up', 'bend', 'knee', 'deep', 'walk', 'tilt', 'tiltm'): L.append(dict(tag=f'cp_{n}_{r}_{v}_{p}', who=n, o=dict(rig2=r), view=v, pose=POSES[p]))
    if name.startswith('rnd'):                                  # rndA_B: seeds A..B-1, new body, rest + poses
        a, b = [int(x) for x in name[3:].split('_')]
        for s in range(a, b):
            body = ['regular', 'thin', 'big', 'pregnant'][s % 4]; h = 'short' if s % 5 == 4 else 'regular'
            for v in ('q', 'f', 'qb', 'b'):
                for p in (None, 'up', 'knee', 'kneeR', 'deep', 'walk'): L.append(dict(tag=f'rn_{s}_{v}_{p}', who=1000 + s * 7919, o=dict(rig2=1, body=body, height=h), view=v, pose=POSES.get(p)))
    if name == 'old':                                           # today's body at rest: cast and 100 random looks, four views
        for n in CAST:
            for v in ('q', 'f', 'qb', 'b'): L.append(dict(tag=f'old_{n}_{v}', who=n, o=dict(rig2=0), view=v))
        for s in range(100):
            for v in ('q', 'f', 'qb', 'b'): L.append(dict(tag=f'old_{s}_{v}', who=1000 + s * 7919, o=dict(rig2=0, body=['regular', 'thin', 'big', 'pregnant'][s % 4], height='short' if s % 5 == 4 else 'regular'), view=v))   # (the same build and height as the rnd set gives that seed)
    return L
print(json.dumps(dict(list=S(sys.argv[1]), own=len(sys.argv) > 2, meta="meta_" + sys.argv[1] + ".json")))
