# Independent review: fix/beard-back (commit 48b8bcc) against main (de6f382)

Reviewer: fresh session, not involved in the fix. 3 December 2026.

## Verdict

**Not ready to release.** The fix does what it says on the cases it was aimed at (Charles, Frank, bearded and long-chin random looks, scarves and
bandanas): the hair-coloured jaw/chin block is gone and the neck, collar or neckwear shows. Front and 3/4 front are untouched everywhere.
But it exposes an older fault in `viewCollarBack`, and that now shows as **lost real hair and holes of background** on a natural set of
colourings (darkest skin with dark brown hair; mid-tan skin with auburn hair). Two smaller doubtful cases as well.

## Builds

- main: `origin/main` de6f382, test build md5 4233f5a4...
- branch: `origin/fix/beard-back` 2bd9de4 (code from 48b8bcc), test build md5 db14b858... Syntax check (perr) clean on both.
- Auto-blink off, all view caches cleared before every picture, each picture drawn 3 times (same harness as wip/beard/tools/shots.js).
- Scripts: `wip/beard/review_tools/` (rvdrv.js driver, rv.js cast + random looks, dk2.js colour matrix, dcmp.py compare, sheet.py sheets).

## Counts

| Set | Pictures | Differ | Front / 3/4 front | Behind | 3/4 behind |
|---|---|---|---|---|---|
| Cast: 7 presets x old/new body x Regular/Short x 4 views | 112 | 12 | 0 | 6 | 6 |
| Random: 120 looks (Regular 24, Short 38, Teen 10, Child 24, Small child 24; adults on both bodies) x 4 views | 480 | 38 | 0 | 18 | 20 |
| Colour matrix: Cleft head, 44 hairstyles x Regular/Short/Child/Small x 5 skin/hair tone pairs x front, behind, 3/4 behind | 2640 | 90 | 0 | 45 | 45 |

Cast differences: Charles 8 (regular rows 36-41, ~84 px; short rows 50-52, ~35 px), Frank 4 (rows 40-41, 11-12 px). Others identical.
These match the builder's own notes.

## Judgement of every differing look (cast + random), enlarged 8x

Correct (block or stripe of hair colour under the nape replaced by neck, collar rise or neckwear; no hole; real hair kept):
Charles (all 8), Frank (4), rnd1_03, rnd1_05, rnd1_14, rnd1_25, rnd1_36, rnd2_11, rnd2_19, rnd2_24, rnd2_25, rnd3_00, rnd3_03, rnd3_09,
rnd3_22, rnd3_24, rnd3_25 (bandana now shows instead of a beard-shaped block), rnd3_28 (long hair strands kept, stripe across neck gone), rnd3_29.

Problems (see review.png, rows top to bottom: Charles for reference, then the cases below):

1. **Real hair lost, background holes (defect).** rnd3_14: Small child, Cleft head, Curly hair, skin tone 1 with hair colour 2.
   Behind and 3/4 behind, rows 83-84: the ragged bottom of the curls at both sides (x 28-32 and 47-53) is gone; 3 px of enclosed background at
   (83, 29-31) in 3/4 behind. The colour matrix shows the same on 11 hairstyles (Ringlets, Curly, Shaggy, Sophia long, Flicked, Fringed,
   Lauren long, Mullet, Pageboy, Sleek, Swept) at Regular rows 40-41, Child rows 65-66, Small child rows 83-84: 90 pictures, 45 with
   enclosed background holes (worst: Ringlets regular, 44 px of hair lost across the whole bottom edge; Sophia long with skin 3 / hair 4,
   a 4x2 background hole inside the hair at lower left; Curly child skin 3 / hair 4, a 2 px hole). Only the tone pairs that share colours
   occur: skin 1 + hair 2 (66 pictures) and skin 3 + hair 4 (24). Short height was not hit in this matrix.

   Cause: `viewCollarBack` finds the nape by colour: every pixel of the back-of-head piece from `cutTop` down whose colour is in the neck's
   palette, across the full width of the piece. SKIN_PALETTE[0] and HAIR_PALETTE[1] share (59,31,17) and (72,41,25); SKIN_PALETTE[2] and
   HAIR_PALETTE[3] share (195,112,72). So hair pixels of those colours are cut too. On main, `viewBackHeadMatch` grew hair back into them
   (that is what hid the fault); now `napeCut` records them and nothing grows there. This is not a per-character issue: it is how the nape is
   identified. Suggested direction (builder's call): identify the nape as skin by where it came from, not by colour (e.g. `viewHeadBack`
   knows which pixels it laid down as skin and could hand over that mask), or at least only record/cut skin-coloured pixels connected to the
   nape inside the neck's columns, never pixels that belong to the hair.

2. **Leftover hair dots on the collar (doubtful).** rnd3_27: Short, regular build, new body, Broad head, Feathered blond hair, Vest. Behind
   and 3/4 behind, row 51 (x 33-46): before, a solid 1-row yellow band; now the vest's collar with 4 isolated yellow pixels left in it
   (the hair's own pixels below the cut line, which used to be joined into the band). Reads as specks.

3. **1-row background slit beside the neck (doubtful).** rnd2_26: Teen, Jowly head, Slicked back hair, Bandana. Behind row 51, x 31-35
   and 44-48 (5 px each side, enclosed between the head's bottom row and the shoulders); 3/4 behind row 51, 5 px. Before it was a hair-coloured
   row (the defect being fixed). Neck and bandana show in the middle. Not clearly wrong anatomically, but it is a new gap of background
   between head and collar. Similar 1-2 px pockets at the outer edge on Charles Short (row 50, x 31-32 at 3/4 behind, x 48 behind) and rnd2_11
   (row 51) read as the natural gap beside the neck and look fine.

## Code review (48b8bcc)

- Memo key: `itemKey(hb)` already includes the cut image's cache key and position; adding `napeCut.sig` (cutTop + count) is harmless and
  makes the dependency explicit. No staleness found.
- Stale `napeCut`: `viewCollarBack` runs inside `viewBack2Dress`; between it and `viewBackHeadMatch` only the leg merge and a reordering run,
  neither moves or replaces the head piece, so `napeCut.x/y` still match `hb.x/y`. The 3/4-behind turn happens after the head match and does
  not read `napeCut`. The old path (`viewItems0` back, line ~4211) calls `viewCollarBack` but not the head match, so the field is unused there.
  If a later step ever moves the head piece between the two, the mask would be off; a check `NC.x === hb.x && NC.y === hb.y` would make that
  safe, but it is not a live bug.
- Coordinates: the mask is in the drawn piece's pixels (`viewPix` is flip-aware), indexed with `X - NC.x`, `Y - NC.y`, consistent with how
  the head match marks the piece. No off-by-one found; the changed rows match `cutTop` in every picture checked.
- The empty branch `else if (!has && wn && cut(X, Y)) { }` also skips the non-hair fill (bald heads), which is intended.
- Holes: see problems 1 and 3. Problem 1 is the real one.

## Not run

- Full test set (`tests/run_all.sh`): the builder ran it on the branch build (ALL PASSED, wip/beard/out/run_all.txt). Not re-run here.
