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

## Progress
- [x] rule coded, builds, syntax OK
- [ ] measure main vs new: cast, 100 random, nk matrix, pick, pose
- [ ] look at differing pictures at 6x
- [ ] before_after.png
- [ ] full test set on final build
