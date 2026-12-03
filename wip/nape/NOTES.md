# Nape band fix (branch fix/nape-band, from origin/main 68a5b2b)
Tools in wip/nape/tools (hr.js: every hairstyle + hijab + bald, regular/short/teen, both bodies, views qb/b/q; band.py detector;
abcmp.py picture diff; holediff.py new clear pixels; cmap.py colour maps; dbg3.js which piece draws each pixel). Scratch renders live in the scratchpad (not kept).

## Cause (measured)
- Short body: the head drops 14 rows but the collar only 10, so the head's nape reaches 2-4 rows below the collar's rise line (row 50; regular: head ends at 39, rise at 40).
- viewCollarBack cuts the nape skin from the rise line down, across the head's whole width.
- viewBackHeadMatch then sees those emptied pixels inside the front's head outline (front chin reaches row 53) and grows hair into them: the 2-row band (rows 50-51).
- Disabling viewBackHeadMatch removes the band (checked). Same on today's body and the new body; regular height never reaches the cut.
- Main: band detector hits 104 short + 104 teen back/3-4-behind pictures out of 184 each.

## First attempt (commit 7d7d351, replaced)
Head match not regrowing the cut nape + cut only under the rise + hairback cleared: fixed short, but changed REGULAR pictures
(Charles, Frank, random looks with a beard-shaped block / low head) -> rejected (regular must be identical).

## Final fix (commit 14646f5): hSink in template3.html, used by viewCollarBack
cutTop = min(roundTop + hSink(yc), yc): the short head (sinks 4 rows further than at regular) keeps the regular head's nape rows; the sunk rows go under the collar.
Regular and drawn sizes: sink 0 -> identical by construction.
- Hairstyle set (A=main, G=final): regular 276/276 identical, front views identical; short/teen b/qb 31-32 of 46 change, rows 50-52; 0 new holes.
- Identity (wip/5c/id, M=main, P=final b6 md5 22a8dc8a): all regular identical; 64 differ, all short + back views, 1673 px, rows 49-51 (55-57 posed); errors none; looks equal.
- Children (hairstyles x child/small x regular/thin x 4 views, 736 pics): identical.
- Gate: byte-identical. perr clean.
- Found, not fixed (pre-existing, regular height too): beard outline grows hair under the nape from behind (Charles, rnd_26).

## Status log
- nape.png composed (wip/nape/out). Full test set on b6 (md5 22a8dc8a0c451a19e2007fe4809c834d, unchanged after the run): ALL PASSED. report.md: the agent's file tool refused to write it; report text given in the hand-back.
