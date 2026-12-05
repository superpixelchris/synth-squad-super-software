# Bare shins on the new body (branch `fix/bare-shins`, 5 December 2026)

Job: on the new body, bare legs below the knee were one block (no gap, no calf or ankle shape), a skin bridge closed Lauren's thigh gap at the
knee, and Sophia's heels showed skin between the spikes of the shoe tops. Chris's decision: bare shins keep a gap, calf and ankle shape as in his
drawings, on every character; shins are still not tapered as a whole.

Not released, not merged, `dist/` untouched.

## Cause (two, both at the source)

1. **The generator's legs are trouser legs.** `mannequin` builds the legs from the tool's standard trouser-leg art, which is straight below the
   knee: thighs touching, shins 2 px apart from the front, and overlapping at 3/4 (the near leg is moved 2 px across). Today's body does not show
   that art bare either: it shapes it in its taper pass, and the cast's own legs ("Lauren legs", worn by Lauren and Sophia) are drawn shaped. The
   4h rule in the tool only cut the inner side of the thigh down to the knee, which is why the gap stopped at a one-row bridge.
2. **The new body ignored the drawn stance.** "Lauren legs" stand 1 px wider each side than the standard leg (thighs 30-38 and 41-49 against 31-39
   and 40-48), and Lauren's shorts and flats, Sophia's dress and heels are drawn for that. The new body put its legs at the standard place, so the
   heels' ankle openings were a pixel off the ankles, and the block of skin showed between the spikes.

## The rule

**Generator** (`mann5.shin`, applied in `rig.parts_rest`; documented in `mannequin/LANDMARKS.md`, "The bare shin and the clad leg"):
from 5 rows below the knee (3 on a child) the side of the shin facing the other leg comes in 2 px and stays straight; the outer side steps in 1 px
at a time, evenly spaced down to the ankle (at most 3 steps, never under 4 wide with the outline). On the regular body this is Chris's drawing row
for row: 7, 6, 5, 4 wide, steps at rows 104, 107 and 110. At 3/4 the far shin comes in 1 px each side, steps near, near, far, and always stays a
clear column from the near shin. One rule for every body, height and view; nothing per character.

Clothes are still made on the straight leg (the "clad" leg: `Parts.worn`), so trousers, skirts and shoes are byte-identical. Thigh, knee, joints
and pivots are untouched.

**Tool** (`rig2Items`, "THE STANCE"): where a character's own drawn bare leg stands somewhere else than this body's leg (read off the two at the
knee row), the leg, what is made on it and its joints move there. The standard leg reads 0 on every body, so nobody but wearers of a
differently-placed drawn leg changes. Not applied under full-length trousers or on children.

## What changed in the pack (`out/pack_diff.txt`, from `tools/cmp_pack.py a13b319`)

All 12 entries (regular, thin, big, pregnant; each also `|short`; regular and thin `|child` and `|small`), all 4 views:
`calvesL`, `calvesR`, `footL`, `footR` (the foot's top row, where the ankle meets it) and, from behind and 3/4 behind, `legL`, `legR` (the whole
leg). Also `thighsR` in `thin|child` and `thin|small` at 3/4 front and 3/4 behind (the knee end of the far thigh, where a small body's knee disc
reaches the shaped rows). Every other field and piece is byte-identical: no garment, no joint, no pivot.

Generator checks on this pack: `checks/kids.py` pass, `checks/ankle.py` 48 figures clean, `checks/dryrun_shift.py` pass (16776 pieces).
`checks/gate.py` fails by design (it wants the regular-height entries identical); `cmp_pack.py` is the check to read instead.

## Numbers (new body against the original pictures; `wip/cast-5g/tools/metrics.py`, auto-blink off)

Silhouette difference = pixels drawn where the original is clear plus pixels the original draws that are left clear.

| Character | View | Whole figure: 5g -> now | Legs and feet: 5g -> now |
|---|---|---|---|
| Lauren | 3/4 front | 251 -> 190 | 135 -> 74 |
| Lauren | front | 78 -> 2 | 78 -> 2 |
| Lauren | 3/4 behind | 250 -> 189 | 135 -> 74 |
| Lauren | behind | 78 -> 2 | 78 -> 2 |
| Sophia | 3/4 front | 257 -> 228 | 140 -> 111 |
| Sophia | front | 70 -> 14 | 58 -> 2 |
| Sophia | 3/4 behind | 261 -> 232 | 146 -> 117 |
| Sophia | behind | 53 -> 9 | 46 -> 2 |

The other five cast members: every figure unchanged (their numbers are identical before and after).

Gap between the shins: Lauren and Sophia front and behind 0-2 px -> 6 px (original 6); at 3/4 0 px -> 3 to 5 px (original 5 to 7: the near leg
is 2 px across, the agreed 3/4 overlap; the far leg is now exactly where and as the original draws it). Generated characters at the ankle, front and behind: regular, big,
pregnant and their short heights 4 px, thin 2 px (the same as today's body); child and small child 4 px, thin child 2 px. At 3/4: 3 px (thin 1 px,
children 2 px, thin children 1 px). In 5g: 2 px or none from the front, none at 3/4.

Today's body: all 156 renders of the cast and of generated characters in shorts and skirts pixel-identical to 5g (one back view of Frank or
Charles differs by 8 to 17 px in the back of the head between any two runs: the known noise).

Random looks (`rnd3.js`, 48 pictures) and posed cast (`jpose.js`): the stance rule changes nothing (identical with and without it, apart from
blinks in `jpose.js`, which leaves auto-blink on).

## Pictures

- `out/before_after.png`: 6x, Lauren and Sophia in 4 views "original | 5g | now"; a bare generated character on regular, thin, big, short and child
  bodies, front and 3/4 ("today's body" stands in for the original, in shorts, since today's body has no bare figure).
- `out/legs_closeup.png`: 10x legs only, Sophia then Lauren, per view original | 5g | now.
- `out/posed_5g_now.png`: posed legs (5g | now) for Lauren, Sophia and generated regular and thin characters, 3/4 and front.

## Still not as the originals

- At 3/4 the gap is 2 px narrower than drawn and the near thigh overlaps the far one: the agreed near-leg overlap. Not touched.
- No knee mark on the new body's bare legs (the originals and today's body draw one). Not part of this job.
- Thin body, bare feet from the front touch (as in 5g).
- On thin adults and thin children at 3/4 the far shin is a narrow straight column (4 to 5 wide) with a 1 px gap: there is no room for more.
- The 4h thigh cut (`trsBareCut`) is still in the tool. With the stance kept it no longer has much to do; it was left alone to keep this change
  small.

## Decisions for Chris

1. **Shaped shins on every bare leg.** Stage 3r did this on today's body and 3s took it out for generated characters because "on the merged thighs
   the narrow shins read as stilts". His new decision asks for it on every character, so it is in; the generated rows of the sheet are the ones to
   look at. Recommendation: keep.
2. **The 3/4 gap** is 2 px narrower than his drawings because of the agreed near-leg overlap. Recommendation: leave.
3. **Children** get the same shape with shorter runs. Recommendation: keep; look at the child column.

## Tools (`tools/`)

`r.sh OUT BUILD.html SCRIPT.js` runs a render script; `bare.js`, `legs.js`, `posed.js` render; `rows.py`, `prow.py` print pixel rows; `same.py`
compares two render folders; `cmp_pack.py` compares the pack with a commit; `mtable.py` makes the table above; `sheet.py`, `legzoom.py` make the
pictures; `probe.js`, `probe2.js` are debugging aids.

## Checksums and tests



Full test set (`bash tests/run_all.sh`, run once at the end on the build below): ALL PASSED. Suite 30 of 30 sections, 0 FAIL, no section crashed,
flags identical to the reference; code round-trip 37 true; version check 0 false; fit checks all passed; template draft check errors [].

| File | md5 |
|---|---|
| `template3.html` | 4c79e2341ad06ed2021ab61c626f2d87 |
| `tests/browser/new_test.html` (the build tested and rendered) | d17d905357c1e909f158746a98e60047 |
| `mannequin/body_pack.json` | 375b3bca0ae3d1f4189d88e664136024 |
| 5g test build used as "before" | 09f664a7f186fbc74541a1cc2a016b12 |
