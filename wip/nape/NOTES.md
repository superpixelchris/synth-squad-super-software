# Nape band fix (branch fix/nape-band, from origin/main 68a5b2b)
Tools in wip/nape/tools (hr.js: every hairstyle + hijab + bald, regular/short/teen, both bodies, views qb/b/q; band.py detector;
abcmp.py picture diff; holediff.py new clear pixels; cmap.py colour maps; dbg3.js which piece draws each pixel). Scratch renders live in the scratchpad (not kept).

## Cause (measured)
- Short body: the head drops 14 rows but the collar only 10, so the head's nape reaches 2-4 rows below the collar's rise line (row 50; regular: head ends at 39, rise at 40).
- viewCollarBack cuts the nape skin from the rise line down, across the head's whole width.
- viewBackHeadMatch then sees those emptied pixels inside the front's head outline (front chin reaches row 53) and grows hair into them: the 2-row band (rows 50-51).
- Disabling viewBackHeadMatch removes the band (checked). Same on today's body and the new body; regular height never reaches the cut.
- Main: band detector hits 104 short + 104 teen back/3-4-behind pictures out of 184 each.

## Fix (template3.html, viewCollarBack + viewBackHeadMatch)
1. The head match never regrows what the collar cut (napeCut mask carried on the head piece).
2. Above the collar the nape is cut only where the rise lies on the neck, or where something is round the neck (below the collar: everywhere, as before).
3. Hair lying behind the head (hairback) is cleared where the nape was cut (it showed through in its own dark colour).
- Hairstyle set: regular 0 changed; front views 0 changed; short/teen back + 3/4 behind: 32 of 46 looks change, rows 50-52 only.

## Status log
- [b5] one remaining 1-px hole: Asymmetric (one-sided hair), new body, 3/4 behind, x44 y51 (the new body's own neck sits 1 px off the turned head there).
- Next: identity harness (wip/5c/id) main vs build, cast pictures, nape.png, full test set.
