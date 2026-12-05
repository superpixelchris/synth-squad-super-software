# Neckwear fix: notes (branch fix/neckwear, from main 5e fab1eec)

Investigation: origin/investigate/neckwear (wip/neckwear/report.md, neckwear.png, tools/).
Picture: out/before_after.png (6x, "today | now"). Tools: tools/ (run.js drives a build; cases.js renders the sets; cmp.py, metrics.py, holes.py compare).

## Changes (template3.html only; pack untouched)
1. **viewWrapFit** (new, called from viewCollarBack). After the collar sets a scarf, muffler or bandana band's rows, the band covers what is on those
   rows: the neck, plus the back of the head's skin (its skin mask, plus skin an earlier collar pass already cut, napeCut). It sits 1 px proud each side,
   centred on that. It is never narrower than viewNeckBack drew it. Only rows from the collar's cut (cutTop) down count: above the cut the back of the head
   keeps its skin and is drawn over the band (the short body), so there is nothing to cover there. Without this limit, a short look with a busty square top
   got a 3 px stray block beside the head at 3/4 behind (random look 8). It was caught and fixed.
   viewNeckBack now hands over its draw function (nbDraw, cached per width) and the band's row count (nbRows).
   Band kinds that go through viewNeckBack: 'wrap' = Scarf, Muffler, Bandana (the regex also lists kerchief, shawl and snood; no such pieces exist).
   'band' = Chain, Necklace, Pendant, Choker, Lanyard, Stethoscope: 1-px cords. viewCollarBack already makes these as wide as the collar's rise, so
   fix 1 is not applied to them.
2. **viewNeckBack** no longer falls back to the neckwear's own front drawing. The band lies on the neck: its row is the row its drawing starts on,
   clamped into the neck's own column (the rows where the neck is at its full width; the neck drawing's last row is a 4 px tip). It is measured on the
   neck at that row. With no neck at all, nothing shows from behind.
3. **pickPiece** (new). Every picker path picks through it: part picker tiles (childPicker, renderVariants), wardrobe try-on tiles (`wear`), the
   catalogue card (ovOpen), reroll one part (rerollPart), showVariant, and the arm tiles. When a different piece is picked, the slot goes back to its
   default place (x, y, and spread for pairs). If it was set to keep its own colours (tint 'none') while the slot's default is coloured, it also goes
   back to the default tint.
   - The colour itself is kept. A tinted piece swapped for another stays tinted. Only "keeps its own colours" is reset.
   - The figure's own parts are left alone: skin- or hair-linked slots, eye whites, pupils and mouth. These move together as a face. Timi's whites,
     pupils and lids are moved up 2 as a set; Lauren's and Darrick's mouths are moved too. Resetting one piece would split them apart.
   - Random looks, preset loading, saved characters, undo/redo and wardrobe outfits do not go through pickPiece, so they are unchanged.
   - A random look started from a preset already resets place and tint (randomizeLook0).

## Measurements (main fab1eec build vs this branch, auto-blink off, same seeds)
A second run of main was identical to the first in every set (0 noise pixels), so every difference below is real.

| Set | Images | Differ | What differs |
|---|---|---|---|
| Cast x both bodies x Regular/Short/Teen x 4 views | 168 | 8 | Charles behind and 3/4 behind at Regular (both bodies): fix 1. Timi behind and 3/4 behind at Regular: fix 2 (see below). Roddy's own preset: identical. |
| 240 random looks x both bodies x 4 views | 1920 | 40 | 10 looks, back views only. 0 front or 3/4 front. |
| Generic figure: 5 neckwear (Bandana, Scarf, Muffler, Chain, Lanyard) x 4 tops x 5 jackets x 3 heights x 2 bodies x both bodies, back views | 2000 | 10 | Lanyard + mockneck + suit only: 1 stray orange pixel beside long hair, now gone. |
| Cast heads x 3 wraps x 5 jackets x (Regular, Regular pregnant, Short, Teen) x both bodies, back views | 1680 | 224 | Charles and Roddy at Regular only. |
| Cast heads x 3 wraps x tall/open tops (mockneck, busty v-neck, busty crew, camisole, hoodie) x Regular/Short x both bodies, back views | 840 | 72 | Charles and Roddy at Regular only. |
| Children (child, small child, 24 looks, neckwear forced) x 4 views | 96 | 0 | |
| Posed (7 cast + 4 looks) on the plain canvas x both bodies x 4 views | 88 | 8 | Charles posed (band widened), Timi posed (stray lanyard pixel at the hijab gone). Back views only. |
| Picker path (Roddy Muffler, Scarf, 3D glasses; Charles Scarf; Frank Muffler; Timi whites; Roddy nose; Frank shoes) | 64 | 20 | Roddy + Muffler and Roddy + Scarf in all 4 views (fix 3, intended). Charles + Scarf back views (fix 1). Re-picking Roddy's own 3D glasses, Timi's whites, Roddy's nose and Frank's shoes: identical. |

Every back-view difference is the band, from the band's rows down. Front and 3/4 front never differ except for a hand-picked piece on a nudged slot.

### New holes, gaps, stray pixels and lost outline (automatic count on every differing image, then looked at 6x)
- Stray pixels: no increase in any set.
- Unlined light edge pixels: fewer in every set (cast 443 to 441; random looks 1630 to 1597; cast-head sets 27402 to 26625 and 7964 to 7698).
- Holes (enclosed clear areas of 6 px or less): +1 per image on Roddy's head with a scarf or muffler on denim, suit or zip-up, and on random look 225.
  It is the band's clear top corner, now boxed in by hanging hair at col 47 (behind) or col 33 (3/4 behind). Before, it was a 4-row strip of
  background between the band and the hair, open to the outside. On screen it is smaller than before. The band's corners are clear by design (as in the mock-up).
- Holes on Roddy + Muffler in front and 3/4 front come from the muffler's own front drawing, now in its proper place.

### Charles
Behind: band cols 31-49 (was 33-46). The skin it wraps is cols 32-48 on rows 36-39. The mock-up said 32-49 because it assumed the head was cols 33-48.
3/4 behind: band cols 31-48. No skin is left beside the band.
At Short and Teen (both bodies, both builds) the muffler is not seen from behind at all. The back of the head sits over it (5d's nape rule). Unchanged.

### Timi (cast change, from fix 2)
Her Lanyard's front drawing starts below her neck. Main measured the front drawing there, giving a 20 px orange cord across her back. It now lies on
her neck, under the hijab, so nothing shows from behind. Her original drawing shows no cord from behind either.
This conflicts with "cast unchanged except Charles". It follows directly from Chris's rule 2; keeping the fallback is the only way to avoid it.

### Reviewer's side notes
- Sophia + Scarf on the new body, skin beside the band's two lower rows: unchanged. Her top has a low back (no collar rise), and the skin is her bare
  shoulders and upper back, not the nape. Different rule; not fixed.
- Frank + Muffler at 3/4 behind, 1 px at col 46 row 50: unchanged. Frank is Short, so the muffler is behind his head, and one corner pixel of the band
  shows past the head's outline. Different rule (fix 1 only ever widens). Same family as "the muffler is hidden at Short".
- Also seen, unchanged: a scarf on a mockneck shows 1-2 white pixels at the collar's corners from behind (tall-collar path).

### Interface checks (tools/ui.js, real build)
- Roddy loaded, clicking the Muffler tile in the part picker: muffler at the default place, tint smart.
- Undo: back to the 3D glasses at (-1, -5), keeping its own colours. Redo: the muffler again.
- Re-picking the piece already worn: no change. None, then Muffler: default.
- A saved character (JSON) reloads with its nudge. Reroll-one-part and the catalogue card also reset.

## Full test set
bash tests/run_all.sh on template3.html md5 58c85d0b, test build new_test.html md5 0a940385 (the same before and after the run; differs from the build the renders were measured on only by BUILD_ID): ALL PASSED (30/30 sections, 0 FAIL, flags identical to reference, round-trip 37 true, version 0 false, fit checks all passed, draft errors []). mannequin/checks/gate.py: all entries byte-identical (pack not touched).
