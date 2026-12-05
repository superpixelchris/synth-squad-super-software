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
- 22:00 full render of br2 (commit baf2662) against 5e: 50,616 pictures, 12 sets (identity sets of rounds 3-6: cast, random looks, hair x head,
  outfit x neckwear x height, long hair, children, posed). Results below. **Stopped here and reported (brief: "if the design proves wrong, stop
  and report").** No release build, no full test set (no final build settled).

## Results: br2 (pure layering) against 5e, pixel for pixel, auto-blink off

Front and 3/4 front: **0 pictures differ** in every set. The pack is untouched (no file under mannequin/ changed).

| set | 3/4 behind differ | behind differ | px gone (rest / posed) | px new | px colour |
|---|---|---|---|---|---|
| rv6 (round 6 review) | 222/3682 | 226/3682 | 141 / 141 | 27 | 1579 |
| sweep6 (outfits x neckwear x heights) | 300/2740 | 225/2740 | 451 / - | 0 | 1309 |
| nw4 (neckwear) | 252/2520 | 216/2520 | 429 / - | 0 | 1288 |
| rv5 | 178/3152 | 197/3152 | 132 / 28 | 8 | 989 |
| rv4 (cast, random, hair x head, posed) | 60/2915 | 89/2915 | 73 / 11 | 2 | 207 |
| r3 | 37/975 | 45/975 | 57 / 125 | 0 | 122 |
| rv | 6/188 | 8/188 | 9 / - | 0 | 25 |
| long (long hair) | 13/1680 | 19/1680 | 57 / - | 0 | 11 |
| kid5 (children) | 16/2048 | 64/2048 | 144 / - | 0 | 0 |
| kidnw (children x neckwear) | 8/192 | 24/192 | 64 / - | 0 | 0 |
| posed (posed plain canvas) | 18/80 | 18/80 | 118 / - | 0 | 13 |
| dk2 | 0/880 | 0/880 | 0 | 0 | 0 |

Every differing picture differs by 1-18 px. Three kinds (out/diff.png, 6x, 5e | branch | difference):
1. **Held fills gone (a regression).** 5e filled the front-outline pixels below the collar line that the back of the head leaves empty, when
   they are shut in or form a 1-2 row slit between the head above and the collar below, with the colour of what is above (skin, hair or line).
   Without it: a 1-px notch at the side of the neck (kid5, every child), a 4x2 gap of background between the hair and the collar (Tied long
   hair: lh_Tied_Aged_regular_r0_4, 9 px), a 1-px notch in the hair's own outline at 3/4 behind (ps0_Tied_Sophia_regular_b_3).
2. **Posed slits (a regression).** At a tilt or nod the head's lowest rows above the collar line turn with the head and the nape stays on the
   neck's bone, so a 1-2 row slit opens under the lifted side. 5e's napeHealPosed filled it with what was above it, hair or skin
   (pc_Charles_tiltM_4: a row of hair; p6_03_nod_3: skin).
3. **Lines softened (a change of look, not asked for).** A collar or rise line next to a nape pixel that now shows takes the inner-line tone
   (e.g. 132,137,145 -> 140,145,153), because the nape is now part of the figure when the outline and tidy passes run (in 5e it was healed in
   after them). Consistent with the art rule (inner lines soft) but it touches 5-10% of back views, so it would need Chris's preview.
   Plus a few px of nape showing beside the head at 3/4 behind on a few looks (ox_jacket_Denim_Bandana_..._3, 5 px new).

## Why the design cannot give 5e's pictures on its own
Layering decides each pixel by what lies over it. 5e's held and posed fills are decided on the composed figure: a gap is filled only if it is
shut in or a slit 1-2 rows tall (open gaps stay clear), and with the colour of the pixel above it, which can be hair, skin or line, from any
piece. No order of pieces can express "fill this background pixel only if it is enclosed, with the colour above". Children make it worse:
rig2Items redraws the body after the head match, so the head match cannot know the figure either.

Experiment (not committed): an underlay, the nape piece also holding the 2 skin rows above the collar line (covered by the head at rest, so
rest pictures stay as br2: checked, 0 differ on long and kid5). Posed (rv6 part 17): px gone against 5e 107 -> 57, but px new 11 -> 61, and it
cannot fill with hair where 5e did (out/diff_underlay.png, 5e | underlay). So it moves the difference, it does not remove it.

## Options for the chief of staff / Chris
A. **Keep pure layering and accept the differences** (simplest code: -168 / +49 lines against 5e). The held-fill notches and posed slits come
   back (1-9 px, mostly 1-2). Not acceptable under "no silent regressions" unless Chris agrees.
B. **Layering plus one composed-figure slit rule in napeEdge** (napeEdge already builds the figure's mask): after layout, close background
   pixels below the collar line inside the front's outline that are shut in or a 1-2 row slit, with the colour above, at rest and posed.
   This is 5e's held/old-place rule re-housed, so the "stack of fixes" comes back, smaller (estimate 20-30 lines, net still well below 5e),
   and pictures would still need checking for identity.
C. **Keep 5e's code** (cut and heal) and do only the tidy-ups that keep pictures identical.
Recommendation: B if a smaller codebase is the goal and Chris accepts the softened lines (kind 3) as the rule-consistent look; otherwise C.
Kind 3 is Chris's call either way (it changes the look of 5-10% of back views).

## Timings
5e build: 2268 s for all 120 render jobs (4 browsers). br2: 2418 s, but for part of that run a second render (the experiment) shared the 4
CPUs, so this is not a fair comparison; not repeated because the build is not final.

## State of the branch
- baf2662: the pure-layering build (br2) measured above. Diff against 5e (template3.html): 49 insertions, 168 deletions.
- Working files (scratchpad, not in git): b/main.html (5e test build, md5 a91edd61cb79b47c9aa7b3beb66bf307), b/br2.html, renders r/main, r/br2.
