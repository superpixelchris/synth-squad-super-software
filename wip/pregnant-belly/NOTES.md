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

## Results (5 December)
- Pack: every non-pregnant entry byte-identical (`cmp_pack.py` against bb8ce37; `gate.sh` says the same and reports only `pregnant` and `pregnant|short`
  as different, which is the point of the change, so its last line reads FAILED until this is the reference). Pieces changed per pregnant entry:
  front 88 of 371 (53 top, 27 trousers, 6 skirt, 1 cut, the torso), behind 103 of 339, 3/4 and 3/4 behind 33 each (trousers and skirts only).
- `checks/kids.py`, `checks/ankle.py`, `checks/dryrun_shift.py` (figure and table moved 3 rows: everything follows): pass.
- Tool, pixel compare of the two builds, auto-blink off (`ident.js` / `ident.py`: 7 cast x both bodies, 32 seeded random looks x both bodies, 4 children,
  4 views = 328 pictures): all identical except the 30 pictures of the pregnant body on the new body, plus back-of-head noise (see below).
- Full test set (`tests/run_all.sh`): ALL PASSED (30 sections, 0 FAIL, flags identical, 37 true, 0 false, fit checks all passed, errors []). Log: `run_all.log`.
- md5: template3.html 788d07c78fbd3d8f9f8fac85cfc89b40, tests/browser/new_test.html 746c2cd2b2b09625bf3b180b7a45ba92, mannequin/body_pack.json 6e960f3ca670751c3aef80ef6e6561da.
- Pictures: `out/before_after.png` (6x, today | now), `out/more_outfits.png` (bare belly over trousers and skirt, tee + skirt, pullover, open suit jacket),
  `out/arms_raised.png`.

## Found on the way (not caused by this change, not fixed)
- TODAY'S body, pregnant, from behind, in a busty top (random look 3 of `ident.js`: Busty v-neck + Female torso): the back view has two states, a wide
  rounded top and a narrow one (164 px apart), and which one is drawn depends on what was drawn before it in the same session (`probe.js`: after a
  3/4-behind drawing it flips, in both builds). Each state is pixel-identical in both builds; only the moment of the flip differs (the old build
  flips after a front drawing, this one after the 3/4-behind drawing). Looks like the same family as the known back-of-head noise: a remembered
  picture reused in another context. Worth its own job.
- The usual back-of-head noise (8 to 22 px, rows 24-42) between two runs of the SAME build on Charles, Frank and three random looks.
- The proof pictures in `mannequin/*.png` are older than the generator on every body; not regenerated here.

## Still wrong / limits
- A jacket is the original drawing: a closed one (waistcoat, zip) hides the belly from the front as before; an open one shows the tee's belly shade.
- From behind nothing says "pregnant" (by design, see decisions): no waist, a straight back.
- With the arms lifted, front and behind now show straight sides (28 wide) with the belly drawn inside, not the 34-wide swell of the 30 Nov proof sheet.
- Cast trousers worn as their original drawing are not cut under the belly (they are drawings); generated ones are.

## Decisions for Chris
1. Front: belly as a round underside between the arms (line + shade on skin; shade only on cloth), no change of outline. Recommended. Alternative: also
   let it stand a pixel or two over the forearms' inner edges (needs a new layer over the arms in the tool; an arm posed in front would go behind it).
2. Behind: nothing shows, the back is plain and straight. Recommended (true to life, and simple). Alternative: a pixel of belly past each arm.
3. Trousers and skirts sit under the bump (bare belly or crop top shows the curve over the waistband). Alternative: over the bump.
4. The outline with arms lifted: straight sides (now) or the wide swell approved on the 30 Nov T-pose sheet.

## Progress
- [x] everything in the brief; not released, not merged, dist/ untouched.
