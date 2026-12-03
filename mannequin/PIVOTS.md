# Pivot standard for the new body (rig2)

Written 30 Nov 2026. The numbers below are produced by `rig.py` (`parts_rest`, `JX`) and stored in `body_pack.json` as `jx` per body, height and view; the tool adds them to its own pivots in `jointRest`. Change the rule in `rig.py`, run `pack.py`, re-embed, rebuild. Do not hand-edit the numbers.

## Rules

1. **A joint is a disc centred on the pivot**, as wide as the limb there. Both halves own the whole disc. The lower half lies on top; the upper half's round end carries its line (hidden at rest); the lower half's round start has none. (`rig.joint`)
2. **A pivot sits on its limb's centre line.** Hip, knee and ankle share one x; shoulder, elbow and wrist share one x. A limb is a straight chain at rest.
3. **Left and right are mirror images about the body's centre line (x = 40.0)** in the front and behind views.
4. **Shoulder:** a ball of radius 3.5 whose top is the top of the arm, so pivot y = arm top + 3.5. A raised arm keeps its shoulder.
5. **Elbow:** halfway between shoulder and wrist (upper arm 13.5, forearm 14).
6. **Wrist:** the end of the forearm, on the arm's centre line. The drawn hand is moved to the same line. It is moved by how far its own centre (where the tool draws it in that view) sits from the line, stored as `armL_hand` / `armR_hand` in `jx`; not by how far the pivot moved, because the tool's own big-body pivots sit a pixel off the hand and arm it draws (4c). From the front the forearm reaches no further toward the body than the hand's first row (the tool's `handClip`), as every original front drawing has it.
7. **Hip:** a ball on the leg's centre line at y = 82, inside the pelvis; the pelvis's lower corners follow it. A lifted thigh shows a round hip, no corner.
8. **Knee:** halfway between hip and ankle (thigh 15, shin 14).
9. **Ankle:** on the shin's centre line where the shin meets the foot (y = 111), above the heel, not mid-foot.
10. **Head:** pivots inside the jaw (y = 36), above the neck's top edge, so a tilt never opens a gap; x is the drawn head's centre (40.5 front and behind, 41 at 3/4).
11. **Waist (torso bone) and root:** on the body's centre line, x = 40; unchanged from the tool (y = 72 and 77.5).
12. **At 3/4** the body sits under the turned head: near-side limbs +2, far arm -1, far leg 0, before rule 2 is applied.
13. **Short height (4f):** short is its own body. The whole limbs of the regular figure have the short rows taken out first, and only then is the figure cut at the short body's own joints, placed by rules 4 to 9 on the short body. The pack entry carries the row of each of the tool's joints (`joint`), and the tool reads it (`hJointY`) instead of lowering its pivots by the rows removed; the offsets here (`jx`) are added after that and are the same at both heights.
14. **A limb should keep its parity** (all odd widths or all even) so its centre line stays on one half-pixel. Known exception: the forearm narrows from 7 to 6, so its lower end is half a pixel off the line.

## What changed from the tool's own pivots (regular body)

| Joint | Tool (all views) | New, front and behind | New, 3/4 | Why |
|---|---|---|---|---|
| Head | 41, 36 | 40.5, 36 | 41, 36 | the drawn head's centre |
| Shoulder L (screen left) | 26.5, 47 | 26.5, 48.5 | 28.5, 48.5 | ball centred under the arm top |
| Elbow L (screen left) | 26.5, 62 | 26.5, 62 | 28.5, 62 | on the centre line |
| Wrist L (screen left) | 26.5, 76 | 26.5, 76 | 28.5, 76 | on the centre line |
| Hip L (screen left) | 33.5, 82 | 35.5, 82 | 37.5, 82 | onto the leg's centre line |
| Knee L (screen left) | 33.5, 97 | 35.5, 97 | 37.5, 97 | onto the leg's centre line |
| Ankle L (screen left) | 35.5, 111 | 35.5, 111 | 37.5, 111 | onto the shin's centre line |
| Toe L (screen left) | 42, 117 | 42, 117 | 44, 117 | goes with the body |
| Shoulder R (screen right) | 53.5, 47 | 53.5, 48.5 | 52.5, 48.5 | ball centred under the arm top |
| Elbow R (screen right) | 53.5, 62 | 53.5, 62 | 52.5, 62 | on the centre line |
| Wrist R (screen right) | 53.5, 76 | 53.5, 76 | 52.5, 76 | on the centre line |
| Hip R (screen right) | 44.5, 82 | 44.5, 82 | 44.5, 82 | onto the leg's centre line |
| Knee R (screen right) | 44.5, 97 | 44.5, 97 | 44.5, 97 | onto the leg's centre line |
| Ankle R (screen right) | 45.5, 111 | 44.5, 111 | 44.5, 111 | onto the shin's centre line |
| Toe R (screen right) | 53, 117 | 53, 117 | 53, 117 | goes with the body |

Thin, big and pregnant bodies follow the same rules; their numbers are in the pack.

## The short body (4f)

Rows (the columns are the regular body's: a short body is as wide as a regular one). Every view; in `body_pack.json` as `joint` (the tool's joint rows), `piv` (the rig's absolute pivots) and `lm` (the landmark table).

| Joint | Regular row | Short row | How |
|---|---|---|---|
| Head | 36 | 50 | drops with the head: 10 rows removed + 4 (a shorter neck) |
| Shoulder (the tool's joint / the rig's ball) | 47 / 48.5 | 57 / 58.5 | arm top 55 + 3.5 (rule 4) |
| Elbow | 62 | **71** | halfway between 58.5 and 83 is 70.75 (rule 5): upper arm 12.5, forearm 12. The row map alone would put it on 70 (11.5 and 13) |
| Wrist | 76 | 83 | the end of the forearm |
| Hip | 82 | 89 | rule 7 |
| Knee | 97 | 100 | halfway between 89 and 111 (rule 8): thigh 11, shin 11 |
| Ankle | 111 | 111 | rule 9 |
| Toe | 117 | 117 | the ground |
| Waist (torso bone), root | 74, 79.5 in the tool | 81, 86.5 | the row map (7 rows are removed below them) |

Because the figure is cut at its joints after the rows are taken out, every joint disc on the short body is round and centred on its pivot. Measured against the body made by cutting the finished regular pieces (4e): torso, hips, neck, thighs, calves and feet are pixel-identical; only the upper arm and forearm differ, on rows 65 to 75, where the elbow disc sits one row lower.

## The child bodies (5a: generator only, not in the pack yet)

A child and a small child are their own drawn bodies (LANDMARKS.md section 8), cut at their own joints by rules 1 to 12. What differs from the adult:

- **Rule 4, shoulder:** the ball is half the arm's width: radius 2.5 on a 5-wide arm, so pivot y = arm top + 2.5. The tool's shoulder joint row stays 1.5 above it.
- **Rule 12, 3/4:** near arm +1, near leg +2, far arm 0, far leg 0 (the trunk is one column narrower each side).
- The shoulder's slope is shorter (5b: child 3, 2, 1, 1 columns in over four rows; small 2, 1, 1 over three; the adult's is 2, 2, 2, 1, 1 over five).

Pivots (x in the tool's 80-wide frame, regular build; thin: arms and legs 1 closer to the centre line):

| Joint | Child, front and behind | Child, 3/4 | Small, front and behind | Small, 3/4 |
|---|---|---|---|---|
| Head (jaw) | 40.5, 61 | 41, 61 | 40.5, 79 | 41, 79 |
| Shoulder L / R | 29.5 / 50.5, 70.5 | 30.5 / 50.5, 70.5 | 30.5 / 49.5, 87.5 | 31.5 / 49.5, 87.5 |
| Elbow L / R | 29.5 / 50.5, 81 | 30.5 / 50.5, 81 | 30.5 / 49.5, 94 | 31.5 / 49.5, 94 |
| Wrist L / R | 29.5 / 50.5, 91 | 30.5 / 50.5, 91 | 30.5 / 49.5, 100 | 31.5 / 49.5, 100 |
| Hip L / R | 36 / 44, 95 | 38 / 44, 95 | 36 / 44, 103 | 38 / 44, 103 |
| Knee L / R | 36 / 44, 103 | 38 / 44, 103 | 36 / 44, 108 | 38 / 44, 108 |
| Ankle L / R | 36 / 44, 112 | 38 / 44, 112 | 36 / 44, 113 | 38 / 44, 113 |

Limb lengths: child upper arm 10.5, forearm 10, thigh 8, shin 9; small child 6.5, 6, 5, 5. Front and behind are mirror images about x = 40.
The head pivot is the adult's (row 36) lowered with the head (25 and 43 rows). Waist bone and root are not placed yet: the tool's are
row-mapped from the adult, and a child has no row map (to be decided when the tool is wired).
Measured by `checks/kids.py`: each joint turned through its range in 10 degree steps (shoulder and hip to 170 degrees each way, elbow and knee to 150), no empty pixel inside any joint's disc, both sizes, both builds, front and 3/4.

## Not yet designed

- Wrist as a disc (the hand is the tool's drawn hand on a square forearm end).
- Toe bone positions (still the tool's, made for the 3/4 foot).
- The skirt following the legs.
- Cloth folds at a deep bend.
- A child body: new proportions mean new pivots by the same rules.
