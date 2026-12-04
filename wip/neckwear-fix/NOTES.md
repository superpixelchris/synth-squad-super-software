# Neckwear fix: progress notes (branch fix/neckwear, from main 5e fab1eec)

Investigation: origin/investigate/neckwear (wip/neckwear/report.md, neckwear.png, tools/).

## Changes (template3.html)
1. viewWrapFit (new, called from viewCollarBack): once the collar has set a scarf/muffler/bandana band's rows, the band covers what lies on those
   rows (the neck + the back of the head's skin, including skin an earlier collar pass already cut: napeCut), 1 px proud each side, centred on it.
   Never narrower than viewNeckBack drew it. viewNeckBack now hands over a draw function (nbDraw) and the band's row count (nbRows).
2. viewNeckBack: no fallback to the neckwear's own front drawing. The band lies on the neck: its row is the row its drawing starts on, clamped into the
   neck's own column (the rows where the neck is full width; the neck drawing's last row is a 4 px tip). No neck at all: nothing shows from behind.
3. pickPiece (new): every picker path (part picker tiles, wardrobe try-on tiles, catalogue card, reroll one part, show variant, sleeve tiles) picks
   through it. A different piece puts the slot back at its default place (x, y, spread) and, if it was set to keep its own colours (tint 'none')
   where the slot's default is coloured, back to the default tint. Not for the figure's own parts (skin- or hair-linked slots, eye whites, pupils,
   lids, brows, mouth): those move together as a face/body (Timi's eyes are moved up 2 as a set).

## Measurements
(filled in as runs complete)
