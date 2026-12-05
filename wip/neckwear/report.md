# Neckwear from behind: Charles's muffler and Roddy's neckwear (investigation only)

Lead artist's report (saved by the coordinator; the sub-agent could not write files). Picture: neckwear.png. Tools: tools/. Test build md5 314b552b on main fab1eec, auto-blink off.

## Bottom line
- Neither preset has a misplaced neckwear offset. Charles's muffler sits where every character's muffler sits, centred on neck and coat (band cols 33-46 behind, centre 39.5).
- Charles still looks slightly off because the band is too narrow for where it lies: his long coat's high collar lifts the band 2 rows onto the bottom of the back of his head (16 px wide vs a 14 px band). Skin shows beside it: 2-3 px right from behind, 3-4 px left at 3/4 behind. A rule problem, not a Charles problem.
- Roddy's own neckwear is the 3D glasses clipped at his chest; nothing from behind is right; his four views on today's body are pixel-identical to the original.
- Review 5's D3 stray band happens only when a Muffler is hand-picked on Roddy: the part keeps the glasses' nudge (dx -1, dy -5) and "keeps its own colours" setting, so the muffler is wrong in every view.

## Cause
1. viewNeckBack makes a scarf band the neck's width + 3 px each side; viewCollarBack sets its height with its bottom on the collar's top row. A high collar puts it on rows belonging to the wider back of the head. Before 5e a hair block covered it.
2. Roddy: the nudge and colour setting live on the part, not the piece, so they carry over when the piece is swapped; and viewNeckBack falls back to measuring the neckwear's own front drawing when the neck isn't on the band's row, so the nudged muffler's band is measured from one stray pixel.

## Recommended source fixes (after the back-of-head rebuild lands)
1. Measure the band on what it wraps: neck and nape together on the band's own rows, plus the overhang, after the collar sets its height.
2. Never measure a round-the-neck band from the front drawing; take its row from the neck.
3. A nudge and colour setting belong to the piece they were made for; picking another piece resets the part (Chris's call).
Fix 1 changes Charles's back views and any scarf on a high collar (before-and-after first). Fixes 2-3 change no cast picture.

## Chris's calls
1. Charles's muffler from behind: (recommended) widen the band to cover the head where it lies, 1 px proud each side (mock-up in neckwear.png); or leave it; or centre on the head (not recommended).
2. Picking a different piece on a nudged part: (recommended) reset to default place and colour rule; or keep the nudge.
3. Roddy's 3D glasses from behind: recommend nothing, as the original.

## Noticed, not chased
- `blinking = false` in tests/browser/lg scripts doesn't stop auto-blink; set `$('autoBlink').checked = false`.
- Frank with Muffler/Scarf at 3/4 behind: 1 px changes at col 46, row 50.
- Sophia with a Scarf on the new body: skin beside the band on its two lower rows (bare shoulders?).
