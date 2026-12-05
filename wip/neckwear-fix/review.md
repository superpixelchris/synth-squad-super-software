# Independent review: fix/neckwear (d2be291) against main (fab1eec)

**Verdict: OK to release, with one note for Chris.** The two intended picture changes (Charles's band and Timi's cord) are right. Nothing is broken. All front and 3/4 front views, Roddy's own preset and the children are pixel-identical. The picker change behaves as specified in the real interface, and there are no console errors.

The note: the brief left out one group of picture changes. A **Lanyard or Stethoscope on a high collar** (Mockneck, or Sophia's top) now shows from behind as a short dash at neck width on the collar. Before, it was a 20 px cord across the back. That is better than before, but still not right. A Chain, Necklace, Pendant or Choker on a Mockneck already looks like this on main. So this is an old fault that now covers two more pieces, not a new one. Picture rows 5 to 8.

Picture: `review.png`, at 6x. Each row is main | branch | branch with the changed pixels in magenta.

## What was rendered (my own seeds and sets; auto-blink off, `blinking = false`)

Both builds were made with `cleanup/rebuild.sh` from `template3.html` at fab1eec and d2be291. Each set was drawn twice per view on a 110x150 canvas.

| Set | Images | Differ | Real change | Run-to-run noise only |
|---|---|---|---|---|
| Cast (7 presets) x both bodies x Regular/Short/Teen x 4 views | 168 | 10 | 8 | 2 |
| 300 random looks (seed 424242 + 7919·i; adults, Short, Teen, Child, Small child, 40 started from a preset), both bodies, 4 views | 1200 | 18 | 6 | 12 |
| Posed (2 poses) on the plain canvas: 7 cast x both bodies, and 30 random looks with Scarf/Muffler/Bandana/Lanyard/Chain, 4 views | 352 | 62 | 60 | 2 |
| Each cast member wearing each of the 15 neckwear pieces, set directly so the preset's own nudge stays, x both bodies x 3 heights x 4 views | 2520 | 152 | 68 | 84 |
| Generic figure: all 15 neckwear x 8 tops (Tee, Shirt, Mockneck, Hoodie, Busty v-neck, Camisole, Charles shirt, Scoop) x 6 jackets (none, Suit, Longcoat, Denim, Zipup, Charles suit). Every combination at Regular on the new body (all 4 views), plus a quarter of 12 more size/build/body combinations (Regular big, pregnant and thin, Short, Teen, Child, Small child; back views, a few with all 4) | 9360 | 514 | 384 | 130 |
| **Total** | **13600** | **756** | **526** | **230** |

**Noise:** I drew main twice more and every differing case 3 more times in each build. A pixel counts as a real change only if the colours it took in all the main runs and in all the branch runs never match. The noise is ears flicking in or out of the hair in the behind view, plus 8 px of hair edge on Frank at Short/Teen. It is the known back-of-head noise: main against main gives the same kind of difference (6/168 cast, 13/1200 random).

**Front (v0) and 3/4 front (v1): 0 differences in all 13600 images**, real or noise.

## Where the real changes are (back views only, 3/4 behind and behind)

| What | Where | Judgement at 6x |
|---|---|---|
| Charles (both bodies, Regular, rest and posed) | band rows 46-50, now cols 46-64 behind | Right: the band covers the skin each side and sits 1 px proud. Rows 1-2. |
| Timi (both bodies, Regular, rest and posed) | rows 55-57: the 20 px orange cord is gone | Right, and matches her original 4-view drawing. Row 3. |
| Scarf / Muffler / Bandana on random looks (120, 298; posed 0, 1, 2, 5, 12, 17, 20, 25, 27) and on cast heads (Charles, Frank, Roddy at Regular) | band rows only | Right: wider and centred on what it wraps. I checked by program that on Frank + Muffler no column the band covered before is uncovered. Row 4. |
| Roddy + Muffler with his old (-1, -5) nudge still on the slot (as an old save or an outfit could carry it), Short/Teen | rows 58-61 | Better: the floating white block beside his shoulder is gone. Row 9. |
| **Not listed in the brief:** Lanyard and Stethoscope on a Mockneck (every jacket, every height, both bodies; 70 images in the generic set) and on Sophia's top (all heights) | rows 54-57 (Regular), 64-67 (Short/Teen) | Better than main, still not right: an 8 px dash at neck width on the collar, narrower than the collar it should go round. On today's body with Denim it sits under the jacket's collar line with a shade row under it. On a Mockneck the Stethoscope's 4 px dash becomes 8 px. On main, Chain, Necklace, Pendant and Choker already look exactly like this on a Mockneck, so this is the same old fault spread to two more pieces. Rows 5-8. |
| Children (Child, Small child, all neckwear, both builds) | none | Identical. |
| Roddy's own preset, every cast preset at rest at Short/Teen | none | Identical. |

## Holes, strays, lost outline (counted by program on every differing image, main -> branch)

- **Strays** (opaque blobs of 3 px or less): never more. Generic set 197 -> 179. Every other set unchanged.
- **Unlined edge pixels** (an edge lighter than the pixel just inside it): fewer. Generic set 3208 -> 2796. Cast-neckwear 517 -> 514. Posed 1990 -> 1981. Cast and random unchanged.
- **Holes** (enclosed clear areas of 6 px or less): unchanged in every set except the generic set, 185 -> 215. I looked at each new one at 8x. None is a missing pixel. They come in three kinds:
  - Bandana + Afro (and Messy): the afro's own clear notches at cols 47/63, rows 44-45, used to open downward through bare skin. They are now closed off by the wider band (row 10). They look the same as before.
  - Scarf/Muffler + Feathered or Tied hair: the 1 px gap between the band's clear corner and the hanging hair, at col 48 or col 62, row 47, is now enclosed on one side (as the fix's own notes say for Roddy).
  - Bandana + Bob + Camisole + Longcoat: the gaps at cols 48-49 and 61-62, row 48, are the same pockets as on main, one pixel smaller.

## Interface (Playwright, real clicks on the Create tabs, the Character menu, the Undo/Redo buttons, and the file input)

Checked in both builds and compared state by state:

- Roddy: Muffler tile -> the Muffler sits at the default place (28, 33) with the smart tint (main kept (27, 28) and 'none'). Undo brings back the 3D glasses at (27, 28) with 'none', pixel-identical to the freshly loaded preset. Redo and Undo again: correct. Clicking the glasses tile when they are already worn: no change.
- A colour Chris set himself (#2266cc, smart) is kept when Scarf is picked over it. Only the place resets.
- Timi Lanyard -> Chain: the tint goes from 'none' to smart, and her eyes, pupils and lids keep their nudge. In the workshop picker, swapping Timi's whites, pupils, lids and brows and Roddy's nose and beard keeps each slot's nudge.
- Lauren Lanyard -> Pendant, then Undo: identical to her preset.
- Frank: hat, glasses and shoe tiles work, and the defaults stay.
- Save character file -> load it through the file input: identical state and pixels. Look code round trip: identical.
- 5 random looks (Random button, seeded): byte-identical slot states in main and branch. Wearing a saved outfit (Roddy's, onto the default character) keeps the outfit's nudge, the same as main. Reroll one part and the catalogue card reset the place, as intended.
- Every preset loaded from the Character menu after all of this: pixel-identical to main, except Charles's back views (fix 1). Timi loaded through the menu did not show the cord on main either in this run, so her change does not appear here. It does appear in the cast set above.
- Console and page errors: 0 in both builds, here and across every render run.

## Code read

- `viewWrapFit`: it only ever widens (`W = max(W0, need)`). When the band is already wide enough but off-centre, it re-centres it. I found no case where that uncovers anything the band covered before. It counts rows from `cutTop` down only, as described.
- `viewNeckBack`: the cache key now includes the neck. "No neck" returns an empty 1x1 piece (shown as nothing). The small child has no neck, and the children renders are identical, so this path does not change any picture today. The neck pixels are read without its `flip` flag, as before. That only matters for a neck drawn lopsided, and there is none.
- `pickPiece` covers every tile path except two. Skirts pick through `setLowerStyle`, which does not reset a skirt nudge, and eyebrow sub-styles call `renderBrows`, whose slot is hair-linked anyway. No preset nudges a skirt, so today nothing differs. Hover try-on restores the whole slot (`trySnap`/`tryRestore`), so a preview cannot leave a reset behind.
- I found no `//` comment inside an expression.

## For Chris (my recommendation first)

1. Release as it is. The cord-on-high-collar dash is better than the old 20 px cord and matches how chains already look. **(recommended)**
2. Before release, also measure cords on what they wrap: the collar's width on a Mockneck or high collar, or hide them there.

Tools: `review_tools/` (`drv.js` + `lib.js` render sets, `cmp.py` diff and defect counts, `classify.py` separates noise from real change, `ui.js` interface run, `zoom.py` sheet).
