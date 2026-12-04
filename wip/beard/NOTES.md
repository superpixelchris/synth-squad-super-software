# Beard-shaped block from behind (branch fix/beard-back, from origin/main de6f382 = 5d)

## Cause (measured)
- Facial hair is NOT what draws the block. Matrix (7 hairstyles x 8 size/body combos x 13 beards + 8 moustaches, behind and 3/4 behind,
  1176 looks): facial hair changes 0 back-view pixels against the same look with none. Charles and random look 26 with beard and
  moustache turned off: the block is identical.
- What draws it: viewCollarBack cuts the nape skin from the collar line (or from the top of what's wound round the neck, a scarf or chain)
  down. viewBackHeadMatch then sees those emptied pixels inside the FRONT head's outline (the face: jaw and chin) and grows hair into them,
  coloured from the hair above (hairFrom skips past the nape skin). A long head (Aged, Jowly, Oval...), or neckwear raising the cut, gives
  a hair-coloured block in the shape of the jaw and chin, which reads as a beard. Same mechanism as the 5d nape band (that fix, hSink,
  only covered the extra sink of the short body).
- It also hits characters with no facial hair: in the identity set 10 of the 16 changed random looks have none (a 1-2 row hair stripe
  under the nape at the collar, rows 40-41 regular / 51 short; or covering a scarf/chain).

## Fix (template3.html)
- viewCollarBack records the pixels it cut on the back-of-head piece (napeCut mask + signature).
- viewBackHeadMatch never grows anything into those pixels (they are under the collar), and its memo key includes the cut.
- No per-character rule. Pack untouched.

## Status log
- b1 built (test build md5 86a5189c), perr clean. Gate: byte-identical.
- Identity (wip/5c/id) M = main build 2873d377, P = b1: 724 pictures, 55 differ, all behind / 3/4 behind, none front or 3/4 front.
  Cast: Charles 16 (regular rows 36-41 ~84 px, short rows 50-52 ~35 px, posed 42-47 / 56-58), Frank 8 (rows 40-41, 11-12 px). Others identical.
  Random looks: 31 (16 looks); 19 of them on 10 looks with NO facial hair (03 11 13 24 51 60 61 65 73 79), 12 on 6 looks with facial hair.
  Today's-body random looks (160) and posed (20) identical. Errors none, looks equal.
- Facial-hair matrix (wip/beard/tools, 10 hairstyles x 8 size/body x none+13 beards+8 moustaches x 4 views, default head): 7040 pictures, 0 differ main vs b1,
  and facial hair never changes a back view.
- Head x neckwear matrix (16 heads x none/Chain/Bandana/Scarf/Muffler x bald/Tufts/Lauren long/Balding/Classic x 8 size/body; front, behind, 3/4 behind):
  9600 pictures, 2548 differ, all behind / 3/4 behind (front 0). Triggers: long-chin heads (Aged, Jowly, Pointed, Darrick, Lauren, Sophia, Frank) with no
  neckwear; any head with Bandana/Scarf/Muffler; Lauren long hair never changes. Rows: regular 36-42, short/teen 50-52, child 61-66, small 79-84.
  Checked pictures by eye at 7-8x: in every case the hair (or skin) grown under the nape goes and the neck, collar or scarf shows, as on heads that never had it.
- beard.png composed (wip/beard/out). Full test set on b1 (md5 86a5189c0951b0a782323e79da8d0276, unchanged after the run): ALL PASSED (wip/beard/out/run_all.txt).

## Round 2: independent review (origin/review/beard-back a4492a9, now in wip/beard/review*)
Findings: (1) real hair lost with enclosed holes where hair shares a colour with the skin (skin 1 + hair 2, skin 3 + hair 4): the nape was
taken by COLOUR; (2) rnd3_27 specks on the vest collar; (3) rnd2_26 enclosed 1-row slit beside the neck.

Causes (measured):
1. viewCollarBack cut every neck-palette colour from the cut line down, across the piece: hair of those colours went too, and nothing regrew it.
   Also, the back view runs viewCollarBack twice (viewItems0's back, then viewBack2Dress on the already-cut piece).
2. The specks were the long back hair (hairback slot), drawn under the head: the nape skin hid it; once the nape went under the collar it showed.
3. The slit's walls were hair the head match grew down the sides into the FRONT's jaw outline below the collar line (Jowly head).
Also found: the head match itself told skin from hair by colour (skinSet), so hair sharing a skin colour was recoloured and textured wrongly
(Ringlets / Flicked with darkest skin: wrong curtain bottom on main, a dark band after the first round's change).

Fix (commits c137e67, 68f61b9):
- viewHeadBack records which pixels it lays down as skin (nape, bald crown, ears): canvas.skin. viewCollarBack takes the nape by that mask
  (colour only as a fallback for a piece without it); the cut piece keeps the mask; a second pass merges its cut with the first (napeCut.top).
- What the nape hid stays hidden: hairback pixels under the cut nape are removed too.
- Head match: below the collar line (napeCut.top) it grows only where the front has HAIR (new hair-only front mask MH), never the jaw/chin.
- Head match tells skin from hair by the same skin mask (isHair, the long-hair window rule).

Checks on b4 (test build md5 6435dffc93ec4f2e6915cabe85d75fad), main = 2873d377:
- Reviewer colour matrix (Cleft, 44 hairstyles x Regular/Short/Child/Small x 5 skin/hair pairs x front/behind/3-4 behind, 2640): front 0 differ.
  Shape (alpha) independent of colour in every back view: 0 pictures differ from the s1h2 pair (main: 101). Colour one-for-one with s1h2:
  173 of 704 back views not (main 357; the rest is the back-of-head palette choice, pre-existing, a few px each).
  "New enclosed holes vs main": 11, all s0h1, 1-2 px; each is identical on MAIN for the non-sharing pairs (s1h2, s0h0): main only filled them
  by the colour accident. 0 new holes on any non-sharing pair.
- Reviewer cast + 120 random looks (592): 52 differ, front 0, new enclosed holes 0; rnd3_14 now loses no pixel.
- Head x neckwear matrix (9600): 2553 differ (all behind / 3-4 behind), front 0, new enclosed holes 0.
- Identity (724): 57 differ, front 0, new holes 0 (first round had 4 one/two-px holes on Charles Short; gone). vs first round: only rnd_49 changes
  more (Crew hair in skin-shared colours under a bobble hat, rows 24-29: the side grown out now carries its edge line like any other colour).
- Gate byte-identical; perr clean.

Full test set on b4 (md5 6435dffc93ec4f2e6915cabe85d75fad before and after): ALL PASSED (wip/beard/out/run_all.txt).

## Round 3: second independent review (origin/review/beard-back-2 84430c5, now in wip/beard/review2*)
Findings: D1 Sophia long stops 1-2 rows short above the collar on long-chin heads (enclosed slits beside the neck); D2 Tied: slits either side of
the strand (rnd2_32, rnd3_09 + a stray pixel on the neck); D3 Curly on Aged: a 3-px step becomes a 1-px jag.

Cause (measured): below the collar line (napeCut.top) the head match grew only where the front has HAIR. On a long chin the front has face there,
so the back's curtain of long hair was not carried down to the collar, and the cut nape beside the narrower neck was left as background, closed off
by the hanging hair (strands, curls, tufts).

Fix (commit 47045ed, viewBackHeadMatch only): below the collar line, a row that long hair runs through (hair in a column that hangs on past the top
of the body, longCol, with hair on the row more than a strand's width across) is hair across the front's outline, down to the collar, as main had it.
Rows without long hair keep the round-1/2 rule (only where the front has hair), so the jaw/chin block and the beard block stay gone on short hair.

Tried and dropped: keeping the nape skin where nothing lies under it (cut only over the neck, the collar's rise, the body). The cut is made on
today's body in regular rows; the new body (rig2Items) and the tidy pass then redraw the neck, the collar and the rise (children drop neckwear),
so "what lies under" is not known there: it closed off new holes (rnd2_12 22 px, Charles 3/4 behind 3-4 px).

Checks on the round-3 build (test build md5 0734746949b9cf2c970463c2cab82790), main = 2873d377:
- Review-2 long-hair sweep (15 long/tied styles x 16 heads x 7 size/body, behind + 3/4 behind, 3360): 444 differ, new enclosed holes 0
  (round 2: 116 pictures with holes).
- Review-2 shots (cast 112, random 680, colour sweep 1350): front 0; new holes 9, all on the skin 1 + hair 2 pair, each identical in shape to
  MAIN with skin 7 (shares nothing): main only filled them by the colour accident. 0 elsewhere (rnd2_32, rnd3_09 fixed; no stray pixel).
- Review-1 colour matrix (2640): identical to round 2 (front 0, shape colour-dependence 0, 11 s0h1 1-2 px explained as before).
- Review-1 cast + 120 random (592): 52 differ, front 0, new holes 0. Head x neckwear (9600): 2553 differ, front 0, new holes 0.
- Identity (724): 57 differ, front 0, new holes 0; vs round 2 only rnd_24 3/4 behind row 39 (6 px, 5 of them now as main).
- Posed (tools/posed.js: 5 long/tied styles x 4 long-chin heads x Regular/Child x 2 poses; fixed clock for the sway): plain canvas 32/80 differ,
  stage with sway 42/52 differ (main vs main with the same clock also differs: the sway carries state), new holes: 1 look,
  Tied on Aged, Regular, head tilted 12 degrees, behind: 3 px. At rest the gap beside the neck there is open to the side (correct, no hair hangs
  over it); tilting the head swings the side hair down onto the collar line and closes it. Main filled it with jaw-shaped hair.
- D3: not changed. The 1-px nub is the front's own curl edge, mirrored (hair the front has); the 3-px step on main was hair grown into the jaw.
- Gate byte-identical; perr clean.

Full test set on the round-3 build (md5 0734746949b9cf2c970463c2cab82790 before and after): ALL PASSED (wip/beard/out/run_all.txt).

## Round 4: third independent review (origin/review/beard-back-3 e142056, wip/beard/review3*)
Findings: D1 Sophia long on long-chin heads loses its outer outline at the bottom corner (2-4 rows) and gains a stray dark pixel inside;
D2 Tied loses 2-6 outline pixels where the band below the nape meets the background (Tied+Bandana on Cleft, Tied+Scarf on Jowly, Tied on Darrick);
D3 (Chris's call) a 1-row line of background beside the neck under Tied on Aged Child with raised arms. Tidy: memo key, cut/hairF order.

Cause (measured with debug maps of the head-match input and output, main against branch): the round-3 fill of long-hair rows ran after the
edge passes and painted the head piece over the hair lying behind the head (hairback), which viewCollarBack had already cut away under the
nape mask ("what the nape hid stays hidden"). Where main showed the hairback's own pixels (its dark line and strands, rows 37-41 Regular),
the branch showed grown texture in the hair's main colour.

Fix (viewBackHeadMatch and viewCollarBack only):
- On a row that long hair runs through below the collar line (found from a first pass), the main pass runs again with the cut lifted
  (pass(LR)): the nape grows exactly as every other row, hairFrom with the darkest tone swapped for the main one, then the edge passes.
  (A round-4 trial that kept the hair's darkest tone on the cut nape gave stray dark rows on Tied+Bandana/Cleft: removed.)
- On those rows the hairback pixels the nape cut took lie there again, the piece's own pixels (viewCollarBack keeps the piece as it was in
  napeHid), and they count as already covered, so nothing grows over them.
- Children: what goes round the neck is left off a child's body (rig2Items), so it no longer raises the nape cut (kidWear). With and without
  neckwear a child is now drawn identically (288/288 back views; main differs in 264).
- Memo key: the nape cut's signature carries an FNV hash of the cut mask (top:count:hash), not just top and count. hairF is declared before cut.
- Tried and dropped: giving cut nape pixels an edge line where nothing lies below (adds lines main never had on 18-60 pictures).

New program check: tools/outline.py MAIN NEW [...]: on back views, outline continuity (a pixel main has on its outer edge in its darkest
local tone that becomes lighter, counted as hair outline lost when the new colour is a hair colour), new enclosed holes, slits open to the
side (gap) and the head come away from the neck (midgap), and front views that differ. tools/d2skin.js: the D2 looks on all 7 skin tones.

Checks on the round-4 build (commit fe9ab98, test build md5 4c6d20e45d9ed00a8d71a64cdb8ddbd2), main = 2873d377:
- Reviewer-3 sets (r3.js cast/random/long x covers/posed + sweep.js, 3956): 371 differ (round 3: 451), front 0, outline_hair 17, holes 7, midgap 6.
  Sweep: Sophia long 0 of 224 differ from main, Lauren long 0, Tied 8 (Tied on Aged: the jaw block gone, outline 0).
  D2 looks: Tied+Bandana/Cleft and Tied+Scarf/Jowly identical to main on every skin tone; Tied/Darrick identical on skins 1-6 (skin 0 is
  main's colour accident). Holes: only the explained posed ones (Charles arms up 4 pictures, prnd1_04_up 1 px, prnd2_06_up = D3).
  midgap: only head-tilted looks (Charles tiltR, prnd2_06_tiltR). outline_hair 17: Curly on Aged (D3 of round 3, the front's own curl edge),
  Sophia long with headwear on Frank/Pointed/Oval and rnd4_22/rnd6_01, all on colour-sharing tone pairs (skin 1 + hair 2, skin 3 + hair 4) or
  children with neckwear, as explained in round 3.
- Long-hair sweep (3360): 336 differ (round 3: 444), holes 0, midgap 0, outline_hair 8 = Curly on Aged only.
- Review-2 shots (cast, random, colour sweep, 2142): front 0, outline_hair 8 (round 3: 33), all colour-sharing pairs; holes 9 = the s1h2 pairs
  of round 3; midgap 0.
- Posed: plain canvas: holes only Tied on Aged head tilted (3 px, as round 3). Stage with sway: 1-px holes on Tied/Sophia that move between
  views from run to run of the same build; main against main on the stage differs on 94 of 160 pictures (sway state): noise.
- Review-1 colour matrix (2640): front 0, shape depends on colour 0, holes 11 = the s0h1 cases of round 1. Cast + random (592): 51 differ,
  front 0, holes 0. Head x neckwear (9600): 2553 differ, front 0, holes 0 (vs round 3: 768 child pictures change, all from kidWear).
  Identity (724): 56 differ, front 0, holes 0; vs round 3 only rnd_24_qb (2 px, now as main).
- Children with/without neckwear (tools/kidnw.js): 288/288 back views identical. Gate byte-identical; perr clean.

Full test set on the round-4 build (md5 4c6d20e45d9ed00a8d71a64cdb8ddbd2 before and after): ALL PASSED (wip/beard/out/run_all.txt).

## Round 5: fourth independent review (origin/review/beard-back-4 f7d80b4, wip/beard/review4*)
Finding: D1 a Bandana on Short or Teen (both bodies) leaves a 1-row line of background each side of the neck at row 51, behind and 3/4 behind
(enclosed when side hair hangs past the nape; an open notch when bald). Doubtful: on Small, one dark pixel at row 83 col 43.

Cause (traced): on the short body the head sinks into the shoulders (hSink), and the cut raised by what goes round the neck is moved down with
it, to the row the head rests on (yc-1, just above the collar). The bandana's back is drawn in place (bottom on the collar's top row), so the
sunk head hides its band and only its 4-px knot shows on that row; the cut took the whole width of the nape there and the head match was told
not to grow, so background was shut in between head and collar. Regular is not affected: there the base cut (the collar's rise) already
covers the rest row and the rows above open to the background beside the neck. Scarf and Muffler are drawn wider than the nape on that row.

Fix (viewCollarBack and the head match's cut test), the rule "whatever raises the cut must cover what it cuts": on the row the head rests on,
when it lies above the collar's own cut line (only on the short body), what goes round the neck is not cut into the nape: its pixels are laid
on the nape where it covers it, and the rest of the row is as without neckwear (the nape stays; the head match grows where it would without).
Laying the pixels on the nape instead of cutting a hole matters at 3/4 behind, which turns the head and the body each by its own columns:
a hole cut in the back view came out a column off the knot (one 1-px hole, lone knot pixels on Afro). Rows higher up are unchanged.
Tried and dropped: (a) cutting the nape only where neckwear covers on every raised row (Regular kept fragments of nape beside the band and got
1-px holes at 3/4); (b) turning neckwear with the head at 3/4 (25 pictures with holes against the collar).

Doubtful pixel on Small (row 83 col 43): the nape's own right-hand line (the shaded side's edge line, as every part is drawn) on its bottom
row above the collar; main hid it under its hair band. Present since round 1 at Small; unchanged here.

Checks on the round-5 build (commit 7f90b1f, test build md5 bc7e7a75a0c26f89db573577301824ad), main = 2873d377:
- Reviewer-4 neckwear focus (nw4.js, 5040): front 0, new enclosed holes 0 (round 4: 132), cmp4 specks 0, outline.py holes 0, midgap 0.
  Bandana against no neckwear at Short/Teen (tools/bnone.js, 672 looks x 2 views): the bandana adds only its knot on row 51 (395), nothing (186,
  under hair), or row 51 plus rows 54/72 on today's body (the front-drawn bandana's own pixels below the collar, as before).
- Reviewer-4 full set (rv4.js: cast, random, sweep, covers, posed; 8024): 1465 differ, front 0, holes 1 (sw_Flicked pregnant s0h1: the
  colour-sharing hole the reviewer explained), midgap 3 (Charles and p4_02 "reach", 1 px, head-turn). cmp4 specks 22 pictures: the Small row-83
  line (18) and s0h1/s1h2 colour pairs (Curly+Tie on Frank teen, Ringlets+Beanie+Scarf), Timi-crop small 1 px.
- Reviewer-3 sets (3956): 373 differ, front 0, holes 7 (the explained posed ones), outline_hair 17 (as round 4); the Bandana Short/Teen gaps gone.
- Long-hair sweep: identical to round 4. Review-2 shots: front 0, outline_hair 8, holes 9 (colour pairs). Colour matrix: as round 4.
  Cast+random 592: 51 differ, holes 0. Head x neckwear 9600: holes 0; vs round 4 only Bandana at Short/Teen (512 pictures, rows 50-52).
  Identity 724: 56 differ, holes 0; vs round 4 only rnd_53 (Short, Bandana: the knot on the nape instead of the collar's rise showing).
  Children with/without neckwear 288/288 identical. Posed: plain canvas only the Tied/Aged tilt case; stage sway noise as round 4.
- Gate byte-identical; perr clean.

Full test set on the round-5 build (md5 bc7e7a75a0c26f89db573577301824ad before and after): ALL PASSED (wip/beard/out/run_all.txt).

## Round 6: fifth independent review (origin/review/beard-back-5 f0dcab8, wip/beard/review5*)

### Round 6 progress (kept up to date in case the session is cut off)
- Done: the principle moved to after the figure is composed. `napeHeal(items, v)` runs in the render after the new body / tidy pass (back and 3/4 behind),
  before mirroring. The cut nape's own pixels are recorded on the head piece (`it.nape.px`, in the piece's box) by viewCollarBack, carried through the
  head match (rebased, and only inside the front's outline) and the 3/4 turn (columns taken out). Whatever nothing covers comes back, with the head's line
  where it meets background. What the head match refuses to grow below the collar line (`nape.held`) is filled only where it is shut in inside the
  figure (nape skin) or is a 1-2 row slit open at the side (what is seen just above it continues down). The round-5 rest-row rule (neckwear painted on
  the nape, napeUnder) is removed: the heal covers it.
- Sweeps (wip/beard/tools/sweep6.js, 6796 pictures, cmp5.py vs main): b29 (round 5) holes 175 / vgap 511 / slit 21 / sever 9;
  b35 holes 0 / vgap 48 / slit 0 / sever 0 / stray 0 / front 0.
- D2 checked: with neckwear the branch draws Sophia long exactly as without neckwear, which is also main's no-neckwear picture (main grew one extra hair row
  only when neckwear was on). The 1-px hole at row 42 col 47 (today's body, Aged) is in main without neckwear too.
- b36 (test build md5 6d25d32c9434..., commit after 9c53ee0 has no code change beyond the `grown` flag already in it): holes 0 / vgap 26 (34 px, all
  1-px, all present in b29 already) / slit 0 / sever 0 / stray 0 / speck 16 (the Short/Teen bandana's bottom row showing under the sunk head) / front 0.
  The 2-row hair slits beside a muffler on Tied (41 pictures in b35) now continue the hair down, as main does.
- Reviewer 5's rv5 set on main and b36 (7576 each): front 0, holes 5 (the reviewer had 22): Charles arms up x2 (accepted posed), and three colour-sharing
  pictures (skin 0 / hair 1) identical to round 5. Slit 2 (posed tilt; Small Curly colour case, identical to round 5). Strays 12, all skin 0 / hair 1 and
  identical to round 5. Vgap 89, 1 px each, mostly Charles at Short/Teen (row 50, the hair's side by the collar, open at the edge).
- Other sets on b36 (cmp5.py against main; "same as round 5" checked by comparing with round-4/5 outputs):
  - Reviewer 4 neckwear focus nw4.js (5040): front 0, holes 0, strays 0, specks 0; slit 21 = Curly on Aged, Regular, the hair's outer side at rows 40-41
    (identical to round 5), and 1 px beside the Teen bandana (round 5 grew hair there on the rest row). Vgap 33, 1 px each.
  - Reviewer 4 rv4.js (8024): front 0, holes 2 (Charles nod, posed; Flicked pregnant skin 0/hair 1, explained in round 4), slit 8 (Curly/Aged as above, 1 Mullet colour pair).
  - Long-hair sweep (3360): holes 0, slit 6 (Curly/Aged as above). Review-3 sets: holes 3, sever 6, all posed (Charles tilt/arms up, prnd2_06 tilt).
  - Review-2 shots: holes 9, all skin 0/hair 1 (as round 5). Colour matrix dk: holes 11, all skin 0/hair 1. Cast+random rv: holes 0.
  - Identity (724): front and 3/4 front identical to main; 102 back views differ (round 5: 56); holes 0, slits 0.
  - Children with/without neckwear: 288/288 identical behind, 144/144 front.
- Known, new this round: posed head tilt on Charles: the nape given back at rest turns with the head, so a few skin pixels show beside his collar
  (beard.png, posed block). The heal runs on the rest layout, before posing.
- Gate byte-identical; perr clean.
- Next: wait for Chris's eye on beard.png (changed looks and the posed Charles tilt).

Full test set on the round-6 build (code 9c53ee0, test build md5 6d25d32c9434530954817c49479552e4 before and after): ALL PASSED (wip/beard/out/run_all.txt).


## Round 7: the nape in the posed figure (coordinator: Charles's tilt shows skin beside the collar)

Progress (sessions can be cut off):
- Done: `napeHealPosed` (template3.html), run after posing, before drawing. Returns at once when no piece is turned, so rest pictures cannot change.
  Rule (b45, commit d30a1d3): the nape belongs to the neck, so it is carried by the neck's own bone, not the head's. Every picture pixel asks which
  rest head pixel the body brings there. Nape shown at rest comes back there wherever nothing lies over it. Nape hidden under the collar at rest,
  held pixels, and the head's own old place (only from as many rows above the nape's top as the turn moves the nape) come back only where they
  would leave background shut in, or a 1-2 row slit between head and collar. A painted head pixel must not also show on the background elsewhere
  (rotation draws some head pixels twice). Background that the fills themselves shut in is filled too.
- Tried and dropped: b37 (nape turned with the head, every uncovered pixel: skin beside the collar), b38 (hidden-at-rest only where shut/slit:
  the turned nape still showed beside the collar), b39 (edge rule: notches), b46 (slits under the turned head beyond the old place: stray
  pixels and edge growth).
- posed.js part 1 (stage canvas with cloth sway) is not repeatable: two runs of one build differ in 116 of 160 pictures. Judge on part 0.
- Next: rest identity against b36 (r7rest.sh), compose7.py posed block, gate, perr, full test set, report.

Round 7 results (b45, code d30a1d3):
- Posed sets against main (holes / sever / vgap / slit / stray / speck), round 6 (b36) -> now (b45):
  rv4 posed: 1/0/2/0/0/0 -> 0/0/1/0/0/0 (1 px: Charles nod, the corner of neck and collar)
  review-3 posed: 3/6/19/11/0/0 -> 0/0/2/1/0/1 (prnd2_06 only: the neck's outer corner beside the collar on a tilt, 1 px slit and 1 px speck as round 6)
  rv5 posed: 2/0/6/1/0/0 -> 0/0/2/0/0/0 (p5_08 tilt, 1 px each view: neck corner)
  posed.js part 0: holes 0, vgap 0, slit 1 (Tied/Aged child pose a, 4 px: no head turn; identical to round 6, a rest-pose case)
  posed.js part 1 (cloth sway): not repeatable run to run, not used.
- Rest identity against round 6 (b36), pixel for pixel: sweep6 6796, neckwear 5040, rv4 8024, long hair 3360, review-3 3956, kids 576,
  no-neckwear 1344, review-2 2142, colour matrix 2640, cast+random 592, quick looks 45, rv5 rest 7368, identity 724: every difference is a posed
  picture (head tilt, nod, arms up, posed.js pose b, sway, identity "pose" views). Every rest picture is identical, and posed.js pose a (arms and
  legs, head still) is identical.
- Gate byte-identical; perr clean. beard.png posed block: main | round 6 | now.
- Full test set on the round-7 build (code d30a1d3, test build md5 5d260a0cac8de431d8b630db9171c601 before and after): ALL PASSED (wip/beard/out/run_all.txt).
