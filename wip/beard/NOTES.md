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
