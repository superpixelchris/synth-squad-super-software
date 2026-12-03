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
- b1 built, perr clean. Identity M (main 2873d377) vs P (b1): 56 differ, all back/3-4-behind views, rows 36-58; front views identical.
