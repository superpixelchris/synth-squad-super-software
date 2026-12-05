# Small defects on the new body: results (5 December)

All changes are in `template3.html`; the generator and the body pack are untouched. Final test build md5 8f6c3d17 (`template3.html` ef7f5810);
baseline = 5f test build, md5 d5b44342. The picture is `out/before_after.png`. Causes as first reproduced are in `NOTES.md`.

## Defect, cause, rule
| Defect | Cause | Rule now | State |
|---|---|---|---|
| Roddy's cuffs, Sophia's hair dots (1-2 px of background) | pieces cut to fit one another, and drawings made for today's body, leave a pixel nobody owns | `rig2Close`: the new body opens no speck today's finished figure does not have; a new speck takes its neighbours' colour, baked into the piece it belongs to | fixed |
| Darrick's collar (2x2 hole), also about 15 of 100 random looks at 3/4 | today's rule "a small hole beside the neck is skin" (neckFill) was lost with the old neck piece | `rig2Close`: a shut-in hole where today's figure shows neck skin shows that skin, as part of the new neck | fixed |
| Detached shoe (really: every slip-on at 3/4; Sophia's heels) | the leg was cut from the shoe's single top row | `shoeClip`: the calf ends where the shoe begins in its own column; the shoe replaces the foot | fixed |
| Skin fringe at a posed shoe | the leg under a shoe was exactly as large as the shoe | `shoeClip`: what lies under a shoe is 1 px smaller than the shoe all round | fixed (cast: 2549 -> 548 faint pixels) |
| Hightop collar beside a trouser hem (also Boots, Tall, Sneakers) | shoe drawing placed for the old leg, wider than the made trouser leg | `shoeFit`: under a made trouser leg a shoe shows only inside the leg's columns, over the rows the leg covers | fixed |
| "Waistcoat edge outside a sleeve" (found as: a jacket over a tank top lost its sleeves) | the bracket "(a jacket's own sleeves stay)" was missing on the new body | a tank top has no sleeves, a jacket's own stay | fixed |
| Tattoos (found on the way): on top of sleeves, left behind by a raised arm, sticking out past the arm | a tattoo was not part of the arm on the new body | a tattoo is on its arm: cut to the arm's pixels, moves with it, lies under the sleeve | fixed |
| Straight cut at a bent knee from behind | the worn trouser leg was cut straight at the knee row | both halves own the knee's disc (as the body's own thigh and shin do) | fixed |
| Slit between the legs at 3/4 (Charles, Timi) | the stance: the near leg overlaps 2 px more (on record) | none without moving every character's legs | Chris's decision |
| Worn shade left when Timi raises her arms | the light pass is baked once at rest (same on today's body) | none that is simple: needs a light pass per pose | Chris's decision (recommend leaving) |
| Neck/collar notches on tilted heads from behind | 5e's cut-and-heal, shared with today's body (7 px vs 6 px there) | the root fix is the nape as its own piece, dropped on 4 December | not changed |
| Dots through a scarf under Sophia's long hair, from behind | hair-back shows through holes of the hair drawing; identical on today's body | (back-of-head code, not the new body) | not changed |

## Numbers (final build against the 5f baseline; auto-blink off)
- Today's body at rest, cast + 100 random looks x 4 views (same heights as the new-body set): 425 of 428 identical; the 3 that differ are "behind"
  pictures in the known back-of-head noise (rows 23-26 or 37-40). Front 107 of 107 and 3/4 front 107 of 107 identical. Today's body, cast poses:
  196 of 196 identical.
- New body, cast at rest (28 pictures): 10 differ, all at a fixed defect: Roddy's cuff dots (5 px), Darrick's collar (4 px), Sophia's hair dots and
  ankles, Lauren's ankles (2 px).
- New body, 200 random looks at rest (`explain.py`, `wears.js`): front 126 of 200 differ, 3/4 front 142 of 200. Every difference is one of: shoe and
  ankle rules (rows 100 and below), a filled hole (front 28 pictures / 54 px, 3/4 55 / 228 px), a tattoo (19 looks), jacket sleeves over a tank top
  (3 looks). Unexplained: none at front or 3/4; 3 behind pictures in the back-of-head noise rows.
- New specks (1-2 px shut-in background that today's figure does not have), cast + 100 looks x 4 views: 138 before, 3 now (3/4: seeds 5, 93, 99).
- Small holes (3-12 px) where today's figure is solid: 30 before, 23 now. What is left is gaps between the two legs or ankles above shoes that touch
  (seeds 22, 23, 32, 29, 34, 94 from front/behind; slip-ons at 3/4: 3 px between the ankles, seeds 17, 22, 62, 87, 90, 92).
- Loose parts over 4800 posed pictures: 212 pictures before (90 with a loose shoe), 122 now (no loose shoe; the rest are earrings and drawn hair strands).
- Skin fringe (`fringe.js`, cast x 4 views x 5 poses): 2549 px showing through shoes before, 548 now; skin beside the sole 100 -> 149 (low shoes now
  show ankle).

## Found on the way and put right before the end
- A fill added as an extra piece (a clone with the same slot name) broke the back of the head on one look (seed 29: the back view is built from the
  front view's piece list, found by slot name). Fills are now baked into their own piece (`bakeAdds`), the tool's usual way. Lesson: never add a
  second piece with an existing slot name.
- Showing the foot above the shoe per column (to close the 3 px ankle gap on slip-ons) put single skin pixels at shoe corners on Charles and Lauren:
  dropped; "the shoe replaces the foot" stays.

## New or still wrong
- Slip-ons under full made trousers now show two rows of bare ankle between hem and shoe at 3/4 (before: background there). Chris should look.
- Shoes with a tall shaft (Boots, Tall, Hightops) under made trousers are now cut to the leg: the shaft no longer stands out beside the hem. This
  changes the feet of roughly 40 of 200 random looks.
- Slip-ons at 3/4 keep a 3 px gap between the two ankles (6 of 200 looks).
- In the extreme deep-knee-bend test pose from behind, 8 of 200 looks have one loose soft-edge pixel under each heel (new; soft edges are accepted).
- The worn-shade defect has no program count: judged from the picture only.
- `viewHeadBack`'s memo key leaves out the neck and the 3/4 pieces it reads: the likely cause of the known "back of head differs between runs"
  noise. Not touched.

## Full test set
`bash tests/run_all.sh` on test build md5 8f6c3d17: ALL PASSED (suite 30 of 30, 0 FAIL, no crash, flags identical to the reference; round-trip 37 true; version check 0 false; fit checks all passed; template draft errors []). The build was not rebuilt during or after the run.

# Second round (5 December, later): the seam rule stands on the new figure alone

Start: session branch head 380b752 (this branch merged with the props, belly and fit-menu fixes). Final test build md5 4b3f6abb
(`template3.html` 128e5fca); session-head test build 6b15d21b. Everything above is the first round; where the two differ, this section is current.

## What was wrong
The first seam rule (`rig2Close`) asked today's finished figure whether a hole was meant. Any place where the new body is rightly different
(a prop moved 1 px by the props fix, the new belly) was then read as "a new hole" and filled: a held mug's handle lost its hole in 54 of 80
mug pictures (4 bodies x 5 sizes x 4 views) on the merged build. It also drew today's figure on every frame, and could not outlive today's body.

## The rule now (no other body is asked)
- A hole one piece has in its own drawing (every pixel round it is that piece's) is art: never touched. Mug handle, earring loop, buckle.
- A gap between drawings the new body does not touch (head, hair, hat, ears, beard, prop: placed as drawn) is art: never touched.
- A speck (1-2 px shut in on four sides, the rule the tool keeps in every posed frame) with a piece of the new body on its rim is a seam: closed in
  its neighbours' colour, baked into that piece.
- The character's own collarbone and neck drawings, with what the tool's neckline rule (neckFill) painted into them, are read as drawings (not as a
  rendered figure): a small shut-in hole lying wholly on that drawn skin shows it. This is what Darrick's collar needs: today's body has a drawn
  collarbone there, the new neck does not reach it.
Tried and dropped on the way: "any small hole between neck and a garment is skin" (filled the gaps under the jaw beside long hair on the plain
figure and on Sophia: wrong, the drawings leave them open), and "every speck between two pieces is a seam" (closed drawn dots under Roddy's ears
and at Charles's hat).

## Checks (final build 4b3f6abb)
- Mug, 4 plain bodies x 5 sizes x 4 views (`mug.js`): against the session head the only differences are holes left open or closed (`seamdiff.py`:
  108 px opened = the handle's 2 px in 54 pictures, 20 px closed = seams; nothing else). Every prop x 5 sizes x 4 views x rest and posed on Charles
  and Timi (`propholes.js`): no prop's own hole is filled. A prop still gets a pixel where a 1-2 px dot lies between it and the body (briefcase and
  hand, shopping bag and leg, keys and leg on the small child): 22 cases listed by the script.
- Earlier rows still fixed: Roddy's cuff dots, Darrick's collar (pixel-identical to the first round), Sophia's hair dots.
- Against the session head, new body, 200 random looks x 4 views at rest: 118 of 800 pictures differ; every differing pixel is a hole closed (200 px),
  a hole left open (17 px) or a fill's colour (25 px); 0 other. Front 75 pictures, 3/4 front 34, 3/4 behind 0, behind 9. Cast at rest: 4 of 28 differ
  (Roddy: the 2 px between his shoes closed, front and behind; Sophia 3/4: a 2 px dot at the jaw closed; one behind picture in the noise rows).
  Posed pictures: 162 of 2400 random and 14 of 196 cast differ, by a few pixels each (658 and 145 px in all).
- Today's body, session head against this build: cast + 100 looks x 4 views 426 of 428 identical (2 behind pictures in the back-of-head noise rows);
  cast poses 196 of 196 identical.
- Counts against 5f (cast + 100 looks x 4 views, new body at rest): new specks 138 on 5f, 11 now (all at 3/4; they are dots between hair pieces
  that today's wider shoulder used to sit behind: no new-body piece is on their rim, so by the rule they are the hair's own gaps); small holes
  30 on 5f, 23 now (the same ones as in the first round: between legs or ankles over touching shoes).
- The belly differences the coordinator saw (dress at 3/4 row 110, Short jacket row 51) fit the same cause (a speck judged by where today's figure
  had one). Row 51 on Short is a dot between hair, jaw and collar: on the plain Short and Teen figures it is now closed on all four builds, whatever
  the belly. The dress case at row 110 was not reproduced separately.
- Not from this job, seen while checking: today's body differs between 5f and the session head on 15 of 100 random looks (60 pictures, rows 42-73
  on the torso and arms). It is identical between the session head and this build, so it comes from one of the other merged fixes.

## New looks to show Chris (in the picture)
- Any 1-2 px dot of background at a new-body piece is closed, also ones today's body has: the 2 px between two shoes (Roddy and many random looks), single dots between hair and shoulder or jaw and collar.
- 11 single dots inside hair at 3/4 stay (see above).

## Full test set
`bash tests/run_all.sh` on test build md5 4b3f6abb (not rebuilt during or after): ALL PASSED (suite 30 of 30, 0 FAIL, no crash, flags identical to the reference; round-trip 37 true; version check 0 false; fit checks all passed; template draft errors []).
