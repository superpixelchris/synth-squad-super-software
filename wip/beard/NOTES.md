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
