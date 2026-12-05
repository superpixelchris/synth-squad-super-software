# Landmarks: one table of rows per body, and heights as bodies

Stage 1 (private copy, pack byte-identical) took every row number out of the generator and put it in one table. Stage 2 (released as
`4f_short_body`) made short a real body: its own landmark table, its own joints, and every garment made on it. This file describes the
generator as it is after 4f.

## 1. The table (`landmarks.py`, the only place a body's rows are written)

| landmark | regular | short | what it is |
|---|---|---|---|
| `head_top` | 13 | 27 | first row of the head drawing |
| `neck_top` | 39 | 49 | first row of the neck under the head (a turtleneck starts one row above it) |
| `shoulder` | 42 | 52 | the shoulder line: first row of the torso, and of every top, dress and jacket |
| `arm_top` | 45 | 55 | first row of the hanging arm |
| `shoulder_joint` | 47 | 57 | the row the tool turns the arm on; a breast begins level with it |
| `chest` | 50 | 60 | the chest at full width, clear of the shoulder slope: widths are measured here |
| `armpit` | 52 | 62 | first row under the arm's join: a sleeve's cap is above it, the armpit fold starts on it |
| `bust` | 58 | 66 | the bust line: the crescent under each breast (under-bust shade is the row below) |
| `elbow` | 62 | 71 | the elbow joint |
| `waist` | 65 | 73 | the waist: the middle of the torso's narrowest rows |
| `navel` | 69 | 76 | the navel; the belly's widest row on the pregnant body |
| `waistband` | 71 | 78 | where trousers and skirts begin (the tool's torso pivot, row 72, is one below it) |
| `torso_end` | 75 | 82 | last row of the torso: a hip-length top ends here |
| `wrist` | 76 | 83 | the wrist joint |
| `hip` | 82 | 89 | the hip joint |
| `crotch` | 84 | 91 | last row of the pelvis: below it the legs are apart |
| `hand_end` | 85 | 92 | last row of the hanging hand |
| `knee` | 97 | 100 | the knee joint |
| `ankle` | 111 | 111 | the ankle joint: a full-length trouser leg ends here |
| `floor` | 117 | 117 | the ground line: last row of the foot |

Worked out from them (properties, not entries): `mid_thigh` = (crotch+knee)//2 = 90 (short 95), `mid_shin` = (knee+ankle)//2 = 104 (short 105).
The short column is not typed anywhere: it is the regular table carried through the short row map (`landmarks.HEIGHTS['short'].table`), with the head 14 lower and the elbow placed by its own rule (halfway between the shoulder pivot and the wrist: 71, where the row map alone gives 70).

- **Thin, big and pregnant share the regular table.** Measured, not assumed: on all four bodies, in front and 3/4 view, every part starts
  and ends on the same row, and the tool's joints in `raw_*/info.json` are on the same rows (47, 62, 76, 82, 97, 111, 117).
- **No per-view tables.** The views differ in columns only.
- **The table is checked against the body every time a body is built** (`landmarks.check`, called from `rig.parts_rest`): torso, neck,
  pelvis, arm top, hand end, foot end, head top and the four leg and arm joints must be on the rows the table says, or the build stops.
  A table cannot silently drift from the drawing.
- Garment lengths are not landmarks. They are worked out from landmarks where they are used: `garments.hems(lm)`, `legs(lm)`,
  `skirts(lm)`, `wear.jackets(lm)`.

| length | row | regular |
|---|---|---|
| top: crop / waist / hip / long | `waist-2` / `waistband-1` / `torso_end` / `hip` | 63 / 70 / 75 / 82 |
| trousers: shorts / knee / full | `mid_thigh` / `knee+2` / `ankle` | 90 / 99 / 111 |
| skirt: mini / knee / long (a dress: one row more) | `mid_thigh-1` / `knee+2` / `ankle-2` | 89 / 99 / 109 |
| jacket: waist / hip / thigh / long | `torso_end` / `hip-1` / `mid_thigh` / `mid_shin` | 75 / 81 / 90 / 104 |

## 2. Conventions

**How a row is written**

1. A landmark: `lm.bust`.
2. A landmark and a few rows, for something drawn at a fixed distance from it: `lm.bust-2`, `lm.armpit+i`. It goes wherever the landmark goes, and keeps its size.
3. A span from one landmark to another, for something that runs between them: `range(lm.armpit+2, lm.waist+3)` (the back crease),
   `range(lm.shoulder, lm.armpit+1)` (the tank cut). It grows and shrinks with the body.
4. Halfway: `lm.mid_thigh`, `lm.mid_shin`.

**Which landmark a thing hangs from**: the one it is physically attached to. A neckline hangs from the shoulder line. A breast sits on
the bust line. A chest pocket ends just above the bust line. A hoodie pouch starts just above the waist. A hem is counted from the landmark below it.

**Art measured off an original drawing stays rigid and is keyed from its anchor**, so it moves with the body and is never squeezed:

- `NECK_ROWS`, `BACK_ROWS`: keyed by rows below the shoulder line (0 = `lm.shoulder`). `COLLAR_ART` starts at shoulder -1.
- All breast art (`DRESS_BULGE`, `DRESS_FARW`, `breasts`, `breasts_q`, the cleavage) is written in rows from the bust line as drawn on the regular body (0 = the bust line, -11 = where the breast begins) and put on a body by `wear.breast_rows`: upper rows hang from the shoulder joint, lower rows sit on the bust line, and on a shorter chest the plain middle rows without room are left out.
- `dress_lit(lm)` (the dress's lit middle): its break rows are `bust-3, bust-2, bust-1, waist-4, waist+2, torso_end, knee-5`.
- The pregnant belly (`mann5.belly_front`): a ball on the front of the trunk, as wide as the hips, its lowest row `torso_end-2`. From the front and
  from behind the trunk itself is the frame alone (chest width straight down from `chest`, the last rows stepping in to the hips). The ball is
  made in `rig.parts_rest` on the body's own table (so the short body has its own), carried by the parts as `p.belly` (None on other bodies; an
  empty shape at 3/4, where the belly is in the outline, and from behind, where it is hidden), drawn on the torso by `rig.whole`
  (`mann5.belly_marks`: line, crescent, a row of shade under it) and followed by the clothes (`wear.hips`, `under_belly`, `belly_shade`).

**What stays a plain number, and why**

- Columns, widths, pixel counts, radii, tone indices, colours, steps ("every 4th row", `%5`), the 27% turn-under of a hem, a sleeve's length as a share of the arm.
- Small row offsets (the `+2` in `lm.bust+2`): that is the convention, they are distances, not positions.
- Rows inside a drawing's own grid: the head art's row index (`skull_base j=26`), the font rows.

**How a function gets its table.** No module-level "current body". A function given the body's parts reads the table and the pivots
from them: `p.lm`, `p.piv` (`landmarks.Parts`, a dict of the parts that knows which body it is; `rig.parts_rest` returns one,
`pack.view_parts` keeps it through the mirrored view). A function with no parts takes the table as its first argument:
`neck_cut(lm,…)`, `neck_rim(lm,…)`, `collar_art(lm,…)`, `tank_cut(lm,…)`, `turtle(lm,…)`, `skin_bust(lm,…)`, `breasts(lm,…)`,
`breasts_q(lm,…)`, `trouser_details(lm,…)`. `mann5.build(body, lm=None)` looks the art's table up by body unless given one; `rig.parts_rest(body, view, height)` returns the parts of that height with that height's table. `rig.PIV` still exists as a scratch copy for the view last built, but `wear.py` no longer reads it.
The joint rows come from the table (`lm.elbow`, `lm.knee`, `lm.ankle`, `lm.hip`, `lm.shoulder_joint`); only the joint columns come from `info.json`.

## 3. Heights (4f)

A height is a row map of the regular figure (`landmarks.Height`: the rows that go, and how much further the head drops).
`HEIGHTS['short']` takes out rows 54, 55 (chest and upper arm), 69 (waist and forearm), 87-90 (thigh), 103-105 (shin) and drops the head
4 more: 14 in all. The raw art is drawn at regular height, so:

1. `mann5.build` builds the regular bare figure from the raw art with the regular table.
2. `rig.parts_rest(body, view, height)` takes the height's rows out of the WHOLE limbs, trunk, neck and hand art (`Height.take`), moves the
   head down (`Height.lower`), and only then cuts the figure into parts at that height's own joints (`lm.elbow`, `lm.knee` ... of the short
   table). So every joint disc is round and centred on its pivot at every height.
3. `pack.py` makes every garment on those parts from their own table. There is no `fit` argument any more: nothing drawn is resized or
   has rows cut out of it.

What changed on the bare short body against 4e (which cut the finished regular pieces): torso, hips, neck, thighs, calves, feet and the
bust are pixel-identical; the upper arm and forearm differ on rows 65 to 75 only, where the elbow disc is one row lower (rule 5).

Each pack entry (body, height, view) now carries, beside `order`, `dx`, `jx`, `parts`:

| field | what | regular | short |
|---|---|---|---|
| `cut` | rows of the regular figure this height takes out | `[]` | `[54,55,69,87,88,89,90,103,104,105]` |
| `head` | how far the head drops | 0 | 14 |
| `joint` | the row of each of the tool's joints | arm_u 47, arm_f 62, arm_h 76, leg_t 82, leg_c 97, leg_f 111, leg_toe 117 | 57, 71, 83, 89, 100, 111, 117 |
| `lm` | the landmark table | section 1 | section 1 |
| `piv` | the rig's absolute pivots (x in the tool's 80-wide frame) | e.g. front: shoulderL 26.5, 48.5 | shoulderL 26.5, 58.5 |

The tool (`template3.html`): `hMap()` gives the row map of the figure being drawn (the new body's from `rig2Short()`, i.e. the pack;
today's body the tool's own `HEIGHT_CUT`); `hBelow`, `hDropHead`, `hResample` and so `heightFit` use it, so original drawings worn on the
new body (jackets, shoes, cast tops, sleeves and trousers, hair, props) are fitted with the pack's row map. `hJointY` reads the joint's row
from `joint` for the new body. `rig2Open` tests the jacket on `lm.waist+1` to `lm.waistband+1`. `jx` (column offsets from the tool's own
pivots, and the shoulder's 1.5 rows) is the same at both heights. The tool does not position joints from `piv`: its own skeleton columns
differ per character (anchor shifts, body insets), and regular height had to stay pixel-identical. `piv` is the record.

## 4. Look decisions made in 4f (each can be overruled in one place)

| what | chosen | where | the other option |
|---|---|---|---|
| shorts, mini skirt, mini dress on a short body | mid-thigh, like regular: shorts end row 95 (4e: 93), mini skirt 94, mini dress 95 | `garments.legs`, `garments.skirts` | `crotch+2` for short only |
| flared skirt | four steps down the thigh, evenly spaced, then every third row below the knee: the knee hem keeps the width it has on the regular body and had in 4e (31) | `wear.skirt` (`steps`) | one step every third row everywhere (29 at the knee on short) |
| trouser crease | starts just above mid-thigh, as on regular: row 94 (4e: row 89, which is above the short crotch, an accident of the old row number) | `wear.trouser_details` | none sensible |
| breast art on the shorter chest | as 4e drew it: the form loses two plain rows in its middle, its top and its underside stay whole (`wear.breast_rows`) | `wear.BREAST`, `BREAST_UPPER`, `breast_row` | rigid, full height: it then starts on the strapless edge |

Also decided the same way: chest pockets, the patch and the FIT print are counted up from the bust line (so they never cross it on a
shorter chest); sleeve lengths are a share of the short arm (a short sleeve is one row longer than in 4e).

## 5. Checks (`mannequin/checks/`)

- `python3 checks/gate.py [reference.json]`: the regular-height entries must equal the reference (default: stage 4e) byte for byte in
  `order`, `dx`, `jx` and every part. 4f: 4 bodies, 1420 pieces each, all byte-identical.
- `python3 checks/dryrun_shift.py [K]`: move the raw art, the table and the short row map K rows down; every piece, joint row, landmark and
  pivot of all 8 entries must come out K lower and nothing else may change. 4f: 11,360 pieces, K = 3, passes. This is the proof that no row
  is hard-coded, at either height.
- `python3 checks/cmp_short.py old.json new.json [-v key [view]]`: what differs between the short entries of two packs, by kind of piece and row.
- `landmarks.check` runs on every body built, at every height: the parts must start and end on the rows the table says.

## 6. What is left as a literal row

`mann5.py` `range(13,42)` in `load_head_q` (where the head sits inside `head_q.png`), the proof sheets' crops in the three `__main__`
blocks, and the short row map itself in `landmarks.HEIGHTS`. Nothing else. (The old `mann.py ... mann4.py` are not imported by anything.)

## 7. For the next body (children)

A child needs its own raw art, or a different row map, plus a head. The generator is ready for either: a body is parts plus a table, a
height is a row map. Not ready: a row map that also narrows the figure (heights only remove rows), breast and belly art for other
proportions, and the tool's skeleton columns, which are still its own.

## 8. Children (5a, shoulders softened in 5b: bare bodies only, not in the pack or the tool yet)

A child is NOT a row map of the adult. It is a body of its own, drawn by rule (`mann5.kid_build`: widths and columns only) on its own
table (`landmarks.CHILD`, `landmarks.SMALL`, the only place its rows are written), with the adult head, unchanged, on a shorter neck. It is
chosen where an adult's height is: `rig.parts_rest(body, view, 'child' | 'small')`, `landmarks.for_body(body, 'child')`; `landmarks.DRAWN`
lists the sizes that are drawn bodies, and each has an identity row map in `HEIGHTS` (nothing is taken out). Builds: `KID_BUILDS` =
regular and thin (no pregnant child; a big child is not drawn yet). A build is the regular child moved by how far the adult of that build
stands in from the regular adult at the chest (`mann5.kid_inset`: thin = 1 column each side; the legs stand a pixel closer, as the thin adult's).

| landmark | regular | short | child | small |
|---|---|---|---|---|
| `head_top` | 13 | 27 | 38 | 56 |
| `neck_top` | 39 | 49 | 64 | 82 |
| `shoulder` | 42 | 52 | 66 | 83 |
| `arm_top` | 45 | 55 | 68 | 85 |
| `shoulder_joint` | 47 | 57 | 69 | 86 |
| `chest` | 50 | 60 | 71 | 88 |
| `armpit` | 52 | 62 | 73 | 90 |
| `bust` | 58 | 66 | 76 | 91 |
| `elbow` | 62 | 71 | 81 | 94 |
| `waist` | 65 | 73 | 81 | 94 |
| `navel` | 69 | 76 | 84 | 96 |
| `waistband` | 71 | 78 | 86 | 97 |
| `torso_end` | 75 | 82 | 89 | 99 |
| `wrist` | 76 | 83 | 91 | 100 |
| `hip` | 82 | 89 | 95 | 103 |
| `crotch` | 84 | 91 | 97 | 105 |
| `hand_end` | 85 | 92 | 97 | 104 |
| `knee` | 97 | 100 | 103 | 108 |
| `ankle` | 111 | 111 | 112 | 113 |
| `floor` | 117 | 117 | 117 | 117 |

Heights: child 80 rows (3.0 heads of 27 rows), small child 62 rows (2.3 heads); feet on row 117.

How the rows were chosen:

- **Head and neck.** The head drawing is 26 rows and the tool's own head ends one row lower, on its chin line; that row is `neck_top`. The
  child shows one row of neck under it before the shoulder line (`shoulder = neck_top+2`), the small child none (`neck_top+1`); the adult
  shows three, the short adult none.
- **Trunk and legs.** Legs (below the crotch) are 20 of the child's 53 body rows under the chin (38%) and 12 of the small child's 35 (34%);
  the adult's are 33 of 78 (42%), the short adult's 26 of 64 (41%).
- **Arms.** 5 wide on both sizes, so the shoulder ball has radius 2.5 (`KID_ARM_R`; the adult's is 3.5) and the tool's shoulder joint sits
  1.5 rows above the ball's centre as on every body (`shoulder_joint = arm_top+1`). The hand ends on the crotch row (child) or one above it (small).
- **Joints by the pivot rules.** Elbow halfway from the shoulder ball to the wrist (`elbow_row(arm_top, wrist, 2.5)`: 81, 94); knee halfway
  from hip to ankle (103: thigh 8, shin 9; 108: 5 and 5); ankle above a foot of 4 rows (child) or 3 (small); hip two rows above the crotch.
- **`bust`** on a child is the chest line, kept so prints and pockets have their landmark; there is no breast art for children.

Widths (front; `mann5.KID`): chest 20 / 18 (adult regular 26, thin 24); no waist: the child's trunk is straight, the small child's is a
pixel wider each side from the waist down (a belly). The shoulder line (5b) is a slope, not a shelf: the trunk starts two pixels outside the
neck (`top`: half widths 6, then 8, never wider than one pixel inside the trunk's side) and is at its full width from the arm's top row; the
arm's outer side carries the line on down (`arm_slope`: child 3, 2, 1, 1 columns in over four rows; small child 2, 1, 1 over three), so the
outline falls away from the neck 2, 2, 2, 1, 1, 0, 1 columns a row (child) or 2, 2, 2, 1, 0, 1 (small child) and the upper arm angles out a few
degrees, as the adult's does (`rig.SHOULDER_SLOPE`). Below the shoulder the trunk's sides are as in 5a (from the front they lie under the
hanging arms, as the adult's do); across the arms 26 / 24, the head is 24; thigh 9 then 8 / 8; calf 7; ankle 6; foot 8
wide and 4 rows / 7 and 3 (adult 10 and 5); side-on foot 11 / 9 long (adult 13); hand 7 wide and 8 rows / 7 and 6 (adult 9 and 11). At 3/4
the trunk is one column narrower on each side and the limbs move under the turned head (near arm 1, near leg 2, far limbs 0).

Shared code that changed to take a second kind of body (the pack is byte-identical): `mann5.build` now also returns what the rig used to
load itself (`arm`, `hand`, `off`, `jf`, `shoulder_r`, `slope`, `hand_centre`), and `rig.parts_rest` reads them from the build, so a body
drawn by rule and a body from raw art go through the same cutting, joints, shading and table check.

Check: `python3 checks/kids.py [K]` (builds every child body; table against body; front and behind symmetric; parts make the whole; moved K
rows with its table everything follows; every joint closed at every angle; only the four tones; the shoulder line steps out at most two
columns a row; no stray shade at the ankle). `python3 checks/ankle.py` checks the ankles of every body, adults included: on a shin the only
shade is the pixel inside the leg's right edge. (Before 5b the round top of the foot piece's ankle disc was shaded as a limb of its own:
`rig.whole` now shades a foot down the side of the whole leg.)

Not done (next stages): child entries in the pack; garments on child bodies (`wear.py` still reads `rig.SHOULDER_R` and `rig.SHOULDER_SLOPE`
for sleeves: a child needs `2.5` and its own slope); the tool (its skeleton columns, a hand piece for the smaller hand, `heightFit` for worn
originals, which has no row map to a child); a 3/4 hand drawing (the generator uses the front hand in every view, as it does for adults).

## The bare shin and the clad leg (stage 5h)

The legs come from the tool's standard trouser-leg art, which is straight below the knee: two bare legs made of it stand as one block. A drawn bare
leg is not: it narrows from the knee to a 4-wide ankle and leaves a gap. So every body has two legs:

- **the clad leg**: the straight one, as before. Everything worn is made on it (`Parts.worn(name)`: trousers, skirts, shoes, the line tones in
  `pack.py`), so no garment changed, and the foot is placed from it;
- **the bare leg**: the clad leg with its shin shaped by `mann5.shin` in `rig.parts_rest`. It is what the pack's `calves`, `foot` and (from behind)
  `leg` pieces hold.

The rule (one for every body, height and view; widths include the outline): from `knee + SHIN_FROM` (5 rows; 3 on a child) the side facing the other
leg comes in 2 px at once and stays straight; the outer side then steps in 1 px at a time, the steps spread evenly down to the ankle (at most 3, never
closer than 2 rows, never under `SHIN_MIN` = 4 wide). On the regular body this is Chris's drawing row for row: 7, 6, 5, 4 wide with steps at rows
104, 107, 110 and a 4 px gap. The far leg at 3/4 (`SHIN_FAR`) comes in 1 px each side and steps near, near, far, and always stays at least one clear
column from the near shin. The thigh, the knee and the joints are untouched: this is the calf and ankle outline of the drawings, not a taper of the
whole leg.

In the tool (`rig2Items`, "THE STANCE"): a character's own drawn bare legs can stand a pixel wider than the standard leg, with shorts, skirt and
shoes drawn to match ("Lauren legs": Lauren and Sophia). The leg pieces, what is made on them and the leg joints (`RIG2_ST`) move by as far as the
drawn leg stands from this body's leg, read at the knee row. The standard leg reads 0 on every body.

`wip/bare-shins/tools/cmp_pack.py <commit>` lists what differs in the pack against a commit (use it where `checks/gate.py` fails by design).

