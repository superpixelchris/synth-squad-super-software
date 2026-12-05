# Small defects on the new body (branch fix/small-defects, from bb8ce37 = 5f + notes)

Job: the small defects left from the last review (CLAUDE.md), found by program, grouped by root cause, one rule per cause. No release.

## Tools (wip/small-defects/tools; pictures go to wip/small-defects/scratch, not in git)
- `h.js <script> [html]`: harness. Loads a build, auto-blink off, gives the script `HH` (cast/random looks, draw, owner maps, text dumps) and `ARGS` (env ARGS or file ARGSF).
- `shots.js` + `mk.py <set>`: batteries (cast poses, random looks x poses, today's body at rest). `dump.js`: who owns each pixel in a box.
- `holes.py`, `scan.py` (loose parts, specks), `outside.py` (edges outside sleeves), `fringe.js` (skin at posed shoes), `crop.py` (enlarged crops).
- Baseline build = 5f test build, md5 d5b44342 (kept in the scratchpad as base.html; rebuild from bb8ce37 to get it again).

## Reproduced (baseline), with cause
1. Roddy's cuffs: 1 px of background at (30,71) and (49,71), front/behind/3-4 behind. The jacket drawing has a 1 px notch there; today's body shows the tee
   in it. New body: the tee is cut to the jacket's row span, the torso to the jacket, the arm to the sleeve. Nothing is left to show.
2. Darrick's collar (3/4): 2x2 background at (46-47,40-41). Today's body: neckFill paints skin into any small hole shut in by clothes beside the neck. The new
   body throws that neck piece away (pack neck), so the rule's result is lost.
3. Sophia's hair: single dots at (30,42) (49,42) (27,44) (52,44) front, (28,44) 3/4: hair drawn over a shoulder of a different shape.
4. Between the legs (Charles, Timi, 3/4): not a hole made by a cut. The near leg overlaps the far leg 2 px more than the drawing (on record, not overruled),
   so the gap between the legs shrinks to a 6 px slit.
5. Detached shoe: NOT only under a maxi skirt. Slip-ons at 3/4: shoeClip cuts the leg from the shoe's single top row down, wherever the shoe does not cover it.
   A slip-on's top row is its vamp bump (row 112) while its opening is at row 114, so two rows of ankle are cut away. At rest the shoe hangs on by a
   corner; when a leg lifts it is loose. 20 of 200 random looks (every Slipons look), 190 of 4800 pictures.
6. "Waistcoat edge outside a sleeve": found as a jacket with sleeves LOSING its sleeves over a tank-cut top (seed 71: Denim jacket over a tank: bare arms).
   The tool's own rule is "tank tops never have sleeves (a jacket's own do)"; rig2Items forgot the bracket.
7. Hightop collar beside a trouser hem (3/4): the shoe is an original drawing placed for the old leg; the made trouser leg lies over it but is narrower there,
   so the collar stands out beside the hem.
8. Worn shade left behind (Timi arms up): the light pass (despeckle) for worn drawings runs once at rest, with the arms down, and is baked into the jacket.
9. Straight cut at a deep knee bend from behind: the worn trouser leg is one piece from behind, cut straight at the knee row.
10. Skin fringe at the shoe sole when posed: the leg under the shoe is kept exactly as large as the shoe; a turned shoe's soft edge lets it through
    (fringe.js: 2738 px over 7 looks x 4 views x 5 poses).
11. Neck/collar notches on turned heads from behind: 5e's cut-and-heal (see wip/nape-piece: the clean rebuild was dropped by Chris on 4 December).

## Progress log
- 5 Dec: harness, baselines (old body 428 pictures, cast poses 392, random 4800), causes above.
