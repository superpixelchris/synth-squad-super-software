# Neckwear from behind: root fix (branch fix/neckwear-root, from main 5e fab1eec)

Not released. Earlier attempts: origin/fix/neckwear (symptom fixes), origin/investigate/neckwear.

## Root cause
Neckwear has only a front drawing. From behind the tool made a new piece by MEASURING THE FRONT DRAWING (its top row gave the height, and when the neck
was not on that row its own pixels gave the width), then two later passes moved and resized it (the collar code, then the head/nape code). Three
independent guesses about one physical thing. Any piece whose front drawing does not sit where its back would (a lanyard starts below the neck, a nudged
slot, a tall collar, a short body) gave a line or block in the wrong place.

## The rule (template3.html: viewNeckBack, viewWrapBand, viewCollarBack)
What shows from behind depends on what the piece IS, never on its front drawing (only its colours are read):
- Braces: straps, as before.
- Wraps (Scarf, Muffler, Bandana): one band on the base of the neck (the collar line; with no collar to rise, the top of the shoulders), over the
  collar. Width = the neck + its thickness each side (scarf 3, bandana 1), and at least 1 px proud of the nape it covers. Head and hair lie over it.
- Everything else (Chain, Necklace, Pendant, Choker, Lanyard, Stethoscope, ties, bow tie, 3D glasses): not drawn from behind.
  The cast originals show no neckwear from behind on anyone (Charles, Timi, Roddy, Darrick).
- pickPiece (from fix/neckwear, Chris's decision 4 Dec): picking another piece resets the slot's nudge and "keeps own colours".

## Tools (wip/neckwear-root/tools)
run.js <build.html> cases.js <outdir> '{"part":"cast|rnd|nk|pick|pose|kids"}'; cmp.py dirA dirB; metrics.py; sheet.py spec.json out.png.
Renders are kept outside the repo (scratch). main build = tests/browser/new_test.html built on fab1eec.

## Details of the rule as coded
- viewNeckBack only says what a piece is (braces / wrap / nothing). It no longer measures anything.
- viewCollarBack makes the band, once: bottom row on the base of the neck (rows base-4..base-1 for a scarf or muffler; base-3..base-1 for a bandana, its
  knot hanging 2 rows below over the collar). base = the collar line where a collar rises; otherwise (turtle neck, low back, bare) the top of the shoulders.
- The nape goes under the band exactly as it goes under a collar (5e's cut-and-heal, unchanged). Width = neck + thickness (3 / 1), at least nape + 1.
- Short and Teen (head sunk 4 rows, as many as the band's rows): no band. Children: none (as before).
- Removed: the cord line, the front-drawing fallback, the collar code's re-placing and re-sizing of the band, roundTop. Not needed: viewWrapFit.

## Results (main fab1eec build md5 c22c5aba vs this branch a22cff29, auto-blink off)
| Set | Images | Differ | Front or 3/4 front | Holes today>now | Stray today>now |
|---|---|---|---|---|---|
| Cast x both bodies x Regular/Short/Teen x 4 views | 168 | 8 (Charles Regular back views; Timi forced to Regular back views) | 0 | 9>9 | 4>4 |
| 100 random looks x both bodies x 4 views | 800 | 50 (13 looks with a cord or wrap, back views) | 0 | 54>51 | 195>187 |
| Every neckwear piece (15) x Tee/Mockneck/Shirt/Busty v-neck x none/Longcoat/Denim x Regular/Short x hair/bald x both bodies, back views | 2880 | 539 (only the 3 wraps and 6 cords; ties, bow tie, braces, 3D glasses 0) | - | 748>748 | 116>56 |
| Cast heads x 3 wraps x 5 jackets x 4 sizes x both bodies, back | 1680 | 620 | - | 497>543 | 2220>2220 |
| Cast heads x 3 wraps x 5 tall/open tops x Regular/Short x both bodies, back | 840 | 324 | - | 228>236 | 1234>1234 |
| Posed, 11 looks x both bodies x 4 views | 88 | 8 (back) | 0 | 3>3 | 66>66 |
| Children, 24 looks x 4 views | 96 | 0 | 0 | | |
| Picker path (8 picks x both bodies x 4 views) | 64 | 22 | 8 (Roddy + Muffler/Scarf: pickPiece, intended) | | |

Extra holes, all looked at 6x:
- Roddy + scarf/muffler: +1 (the band's clear corner now boxed in by his hanging hair; smaller on screen than the gap it replaces).
- Sophia + Scarf on her own low-back top (8 images): the band now lies under her long hair, and 5 pixels of it show through the strand gaps of her
  hairline. Today the same dots already show with a scarf on a camisole. Cause is in the hair/nape code (hairline gaps are skin pixels of the back of
  the head), not the band. Not her preset. Left alone.
Also: Darrick + a scarf (not his preset): the band now shows over his fur shoulders (today it was hidden under them).
Timi as herself (Short) never showed the cord; the 20 px line was Timi set to Regular.

## Progress
- [x] rule coded, builds, syntax OK
- [x] measured main vs new (table above), differing pictures looked at 6x
- [x] out/before_after.png (tools/before_after.py from the 'show' set)
- [x] full test set on final build (below)

## Full test set
bash tests/run_all.sh on template3.html md5 07399112, test build new_test.html md5 a22cff29 (same before and after the run; the build the renders were measured on): ALL PASSED (30/30 sections, 0 FAIL, no crash, flags identical to the reference, round-trip 37 true, version 0 false, fit checks all passed, draft errors []). mannequin/ untouched (pack unchanged).
