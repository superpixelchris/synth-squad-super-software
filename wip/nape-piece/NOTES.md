# The nape as its own piece (branch refactor/nape-piece, from origin/main fab1eec = 5e)

Job: rebuild 5e's back-of-head code more simply with identical pictures (brief from the chief of staff, 4 Dec).

## Design (as built)
- viewHeadBack's skin mask stays (source fix). The head match's rule "below the collar line grow nothing the front has but hair" stays.
- viewCollarBack no longer cuts the nape away: the skin-mask pixels from the collar line (cutTop, unchanged) down are moved off the
  head into their own piece, slot id `nape` (in the head group while the views are built, so the 3/4-behind turn, the front-head shift
  and a child's head rows move it with the head). A second pass over a piece already split adds to the nape it has.
- drawPuppet draws the nape first, under everything (one line after viewItems). So it shows exactly where nothing else of the figure lies,
  which is 5e's napeHeal rule, and it is hidden where the collar, its rise or neckwear lies. boneOf puts it on the neck's bone (torso),
  so posed it stays with the body, as napeHealPosed's rule did.
- napeEdge: where the nape shows on the figure's outer edge it takes the line (5e's napeHeal line rule, the same tone).
- The head match grows nothing on the nape (its mask replaces napeCut), trims the nape to the front's outline as it trims the hair behind
  the head, and hides the hair behind the head under the nape except on rows long hair runs through (replaces napeHid and the restore).
- Removed: napeMove, napeHeal (held/shut/slit fills), napeHealPosed, drawM, the napeCut/nape/napeHid records.
- Why under everything and not "above the neck": 5e shows the neck over the cut nape (its heal filled only background), so drawing the
  nape first is what gives 5e's pictures; between two skin pieces the order only shows at their outlines.

## Progress
- 21:00 branch made, 5e build (main.html md5 a91edd61) rendering every set into the scratchpad (rv6, sweep6, long, dk2, kid5, kidnw, posed, nw4, rv5, rv4, r3, rv).
- First build (br2): front and 3/4 front identical so far. Differences seen in rv6 parts 0, 9, 17: (a) a collar line next to a nape pixel
  that shows is now the inner-line tone (despeckle sees the nape as part of the figure; under the neck it already was); (b) 5e's held
  fills (1-row slits between the hair's side and the collar) are gone; (c) posed tilt: a 1-row slit under the lifted side of the head.
