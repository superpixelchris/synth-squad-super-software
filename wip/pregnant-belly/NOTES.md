# Pregnant belly on the new body: working notes

Branch `fix/pregnant-belly`, started from `claude/vibrant-planck-tbe43p` (bb8ce37 = release 5f plus notes). Not released, not merged.

## The job
On the new body the Pregnant body's belly did not show from the front or from behind. Find why, decide what each view should show, build it in the
generator, clothes included. Every non-pregnant pack entry byte-identical; today's body and all non-pregnant characters pixel-identical in the tool.

## Root cause (measured)
1. The belly was drawn by WIDENING THE TRUNK, and front and behind share one trunk shape. The widened rows reached columns 23 to 56: exactly the outer
   edges of the hanging arms (23-29 and 50-56). From the front the arms lie over the trunk, so all of it was hidden: between the arms (columns 30-49)
   the pregnant body was pixel for pixel the regular one.
2. From behind the trunk lies OVER the arms, so the same widening became a 34-wide back that covered the forearms (it read as a fat back, not a belly).
3. The belly's underside line and shade that Chris approved on 30 Nov existed only in the T-pose proof renderer (`mann5.render`: `flank`, `under`, the
   torso/pelvis pair). The pack is drawn by `rig.whole`, which had no belly at all.
4. Clothes are the trunk let out a pixel, so they inherited it: a tee stuck out a pixel past each arm in front (columns 22 and 57), covered the arms
   from behind, and trousers took a 30-wide seat with a step at 3/4.

## What it is now (one rule: the belly comes forward, not out to the sides)
- `mann5.build`: the pregnant trunk, front and behind, is the frame alone: chest width (28) straight down, last two rows stepping in to the hips.
- `mann5.belly_front` / `belly_under` / `belly_marks`: the belly is a ball on the front of the trunk, as wide as the hips (24), lowest row = torso_end-2.
  Rows only from the landmark table and the hips (short body: made on the short table).
- `landmarks.Parts.belly`: None = no belly; front = the ball; 3/4 and behind = empty shape (turned it is in the outline; behind it is hidden).
- `rig.whole`: draws the underside on the torso piece: soft line, one row of shade under it (overhang), crescent of shade inside it on the right half.
- `wear.py`: `hips` (trousers and skirts are made on the hips, under the belly; in front the ball is cut out of them and drops a row of shade:
  `under_belly`), `belly_shade` (a top: shade below the underside down to the hem + the crescent, no line; replaces the 27% band in front),
  dress: the belly lit, crescent, two rows of shade under it.
- 3/4 and 3/4 behind: body unchanged (the raw art's bump). Trousers and skirts there now sit on the hips (no boxy seat).
- Behind: the back, no belly.

## How to run a round
`bash wip/pregnant-belly/round.sh <reference pack.json> [tiles dir]` (pack, compare, embed, quick build, render tiles), then
`python3 sheet.py out/x.png "today=tiles/base:1" "now=tiles/new:1"` from this folder. `tiles/base` is rendered from the build of bb8ce37
(`HTML=file:///...base.html node ../../tests/browser/lg/run.js render.js` inside `tiles/base`). The reference pack is `git show bb8ce37:mannequin/body_pack.json`.

## Progress
- [x] root cause, design, generator, pack, embed (non-pregnant entries byte-identical: cmp_pack.py)
- [ ] posed check (arms raised), other outfits (crop top, skirt, long top)
- [ ] generator checks (gate.sh, kids, ankle, dryrun_shift), tool pixel compare for non-pregnant, full test set
- [ ] before_after.png at 6x, report
