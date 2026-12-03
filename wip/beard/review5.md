# Beard-back: fifth independent review (branch fix/beard-back, fcd5299, against main de6f382)

**Verdict: problems. Not OK to release.** The beard fix itself works: Charles and bearded looks are right, nothing changes with skin tone, and children look the same with or without neckwear. But the round-4 slit (D1) is not gone. It still shows wherever the collar line sits higher than a tee's, with no neckwear needed: jackets and coats, and busty tops at Short and Teen, plus the Longcoat and Darrick suit at Regular. There are also two smaller new defects (D2, D3).

Builds: test builds from `bash cleanup/rebuild.sh`, auto-blink off. main md5 ea1c583e, branch md5 bd0dee35. Syntax check clean. No page errors in any run.
Noise: 1668 main pictures rendered a second time, 0 differ.

## Counts (my own seeds and samples; tools in review5_tools/)

| Set | Pictures (per build) | Differ | Front / 3/4 front differ | New enclosed holes |
|---|---|---|---|---|
| rv5.js, all parts (below) | 7576 | 1878 | 0 | 22 (16 not a colour pair) |
| - cast: 7 presets x today's/new body x Regular/Short/Teen x 4 views | 168 | 16 (Charles 12, Frank 4) | 0 | 0 |
| - cast x all 15 neckwear x Regular/Short/Teen (new body) | 1316 | | 0 | 0 (but D3) |
| - 240 random looks (seed 31337+P*7919), every 3rd with forced round neckwear, all heights, both bodies | 960 | | 0 | 1 (D1) |
| - every neckwear x every height x every build x both bodies, random hair/head/beard/skin | 1452 | | 0 | 0 |
| - 9 round neckwear x 11 hats + Hood x 5 heights | 1080 | | 0 | 1 (colour pair) |
| - every top, jacket, skirt/dress, mantle, cape x 6 neckwear states x Regular/Short/Teen (busty on regular/big/pregnant) | 1728 | | 0 | 12 (D1 x 11, D2 x 1) |
| - children: every top, skirt and 4 jackets x 7 neckwear states x Child/Small, with hats | 868 | | | 1 (colour pair) |
| - posed: cast (with Scarf) + 12 random looks; arms up, head tilt, reach | 228 | | 0 | 4 (raised arms: accepted) |
| Outfit sweep, no neckwear: 28 tops + 14 jackets + 2 dresses x Short/Teen/Short-pregnant/Regular x Feathered/Bob x both bodies | 2112 | 552 | 0 | **126 (all D1)** |
| Jackets x 3 tops x 5 neckwear states x Regular/Short/Teen | 1350 | 990 | 0 | 81 (all D1) |
| Busty/low tops x long hair x neckwear x builds | 960 + 72 | 6 + 26 | 0 | 2 (D2) |
| Children: same look with no neckwear and with each of 15 neckwear (branch) | 3840 pairs | **0 differ** (main: 402) | | |
| Children, main vs branch (that set) | 3072 | 1324 | 0 | 0 |
| Skin: 40 looks x 7 skins (hair colours that share a skin colour), back views | 280 | silhouette depends on skin: branch 0 of 80, main 4 | | |

## Defects

### D1 (still open): background between the head and the collar inside the figure
- **What:** the nape is cut down to the collar line. What then covers it (the collar's rise, or a band) is narrower than the nape, and the head match won't grow anything into the cut, so 1 to 3 px of background are left each side of the neck. Where side hair hangs past the nape (Bob, Feathered, Textured, Sophia head hair) they are enclosed holes. With short hair they are open notches.
- **This is not the neckwear trigger round 5 fixed.** It shows with **no neckwear at all**, on any garment whose collar line sits a row higher than the tee's. Neckwear on top of those garments doesn't help.
- **Looks, views and rows (enclosed holes, my sweeps):**
  - Short and Teen (rows 49-51), mostly the thin build (Teen is always thin):
    - Suit, Denim, Zipup, Frank suit (also on the regular and pregnant short builds), Darrick suit (row 49), Longcoat (row 50), Shed overalls. Behind and 3/4 behind, 1-3 px each side.
    - Busty crew, scoop, square and v-neck on every short build: 3/4 behind only, row 51, cols 32-33 and 44-46.
    - Today's body as well, e.g. r5_5_27 (Short, Busty crew, Pendant): row 51, cols 33-34.
  - Regular height (rows 36-38):
    - Longcoat (regular build): behind and 3/4 behind, row 38, cols 34-35 and 44-45.
    - Darrick suit (thin): row 37.
    - Longcoat (thin) with Scarf/Muffler.
- **Main** draws a hair band (the 5d-type band) or a jaw block there. The branch takes it away and leaves background.
- **Size:** 126 of 2112 pictures in the no-neckwear outfit sweep, and 81 of 1350 in the jacket x neckwear sweep.
- **Pictures:** review5.png rows 1-6.
- **Cause (from the code):** `covered()` in viewCollarBack cuts every nape row from `cutTop` (on Short/Teen, the rows between the sink and the collar), and `cut()` in viewBackHeadMatch keeps them empty. Only the rise (`w = neck width + 3`) or a round piece is drawn over them, and on these garments and builds both are narrower than the head's nape. Requirement (e) needs the cut to stay inside what covers it, or the cover to span the cut, whatever raised it. Neckwear is only one of the causes.

### D2 (new, minor): with neckwear, the collar band shows across the bottom of long hair (busty scoop/v-neck, pregnant)
- **Looks:** pregnant body, Busty scoop or Busty v-neck, Sophia long hair, any neckwear that goes round the neck (Bandana, Scarf, Muffler, Chain). Both bodies.
- **View and rows:** 3/4 behind only, row 42; on today's body with the Aged head, rows 42-43 plus a 1-px hole at row 42, col 47.
- **What:** main runs the long hair down to the top. The branch cuts its bottom row or two and shows the garment's dark edge and a row of skin across the hair. Without neckwear the two builds are identical. This breaks (c).
- **Size:** 6 of 960 in my long-hair sweep, plus the original find.
- **Picture:** review5.png row 9.

### D3 (new, minor): the Roddy preset with a Muffler: a row cut clean through the neck
- **Look:** Roddy preset with the Muffler chosen (his neckwear slot carries an offset), Regular height.
- **View and rows:**
  - New body, behind and 3/4 behind: row 38 is background across the whole neck, between the nape and the neck.
  - Today's body: the same row, as a hole.
- **What:** the Muffler's back band is drawn off to the side of the figure (cols 25-31), in main as well, so that placement is old. But the branch still raises the cut for it at the neck, and nothing covers it there. Not seen with Scarf, Bandana or Chain on Roddy, nor with a Muffler on any generic look.
- **Pictures:** review5.png rows 7-8.
- **Cause:** at Regular height `covered()` is true for every row, so the cut doesn't check whether the round piece actually lies over the neck.

## Doubtful (Chris's eye)
- **Neck side line beside a bandana:** at 3/4 behind, Regular, the bandana band is 1 px narrower than the neck on the near side. A 1-px column of the neck's skin outline shows down its left edge (col 34, rows 37-41), so the band reads as sitting inside the neck rather than round it. This accounts for most of the 52 "edge" flags at (39-40, 34). Picture: row 12.
- **Bandana with a high collar line (Longcoat, Regular):** the band lies directly under the hair and covers the whole nape, so no skin shows. Picture: row 13.
- **Small child, Sophia long:** a 2-row window of nape skin (rows 81-82) inside the long hair at 3/4 behind. Main draws the same when there is no neckwear, so it is not new. The branch now draws it with neckwear too (by design for (d)).

## Checked and fine
- **(a)**
  - Charles at Regular, Short and Teen, both bodies, posed: the grey jaw block is gone and the white collar shows (rows 10-11).
  - Frank rows 40-41 the same.
  - Bearded random looks and beards in the neckwear sweep: no jaw-shaped block left.
- **(b) Skin tone:** shape never depends on skin tone in the branch (0 of 80). Main had 4.
  - Every stray, speck and outline flag in a colour-sharing pair (skin 0/hair 1, 1/2, 2/3, 3/4) matched what main draws on the other skins. Example: row 14, where Crew on Child at skin 0 / hair 1 gives the same as skins 1-6.
- **(c) Long and tied hair:**
  - Lauren long, Ringlets and Pageboy: 0 changes over 960 pictures.
  - Sophia long: only D2.
  - Tied: the tail now runs down to the collar, with the outline kept.
- **(d) Children:** 3840 of 3840 with/without-neckwear pairs are identical in the branch. Main/branch on children: 0 new holes.
- **Earlier fix holds:** Bandana, Scarf, Muffler, Choker and Chain on a tee at Short and Teen, both bodies: 0 holes. The round-4 D1 trigger is fixed.
- **Front and 3/4 front:** 0 differ in every set.
- **Known and accepted (not counted as defects):**
  - Small row 83 (all 32 speck flags, plus the posed raised-arms holes and slits for Charles, p5_08 and p5_10).
  - Small slits at regular 3/4 behind beside a bandana knot (hc_Bandana_Docker col 34 row 37; hc_Choker_Beanie col 33 row 40): open, 1 px, the gap beside the neck.

## How measured
review5_tools:
- `drv.js`: the driver. `node drv.js HTML OUT PART script.js`; set `LOOKS=file.json` for look5.js.
- `rv5.js`: the main sets, parts 0-20. `runall.sh` runs every part on both builds.
- `look5.js`: renders named looks. Used for the outfit, jacket, long-hair and Roddy sweeps.
- `kid5.js`: children with and without each neckwear.
- `skin5.js`: one look on all 7 skins.
- `cmp5.py`: my checks. Differences and rows, front differences, new enclosed holes, background new to the branch, slits, `sever` (a row cut through the middle of the neck), strays, outer-edge pixels that stop being a line, and specks.
- `sheet5.py`: main | branch | difference pictures. `zoom.py`: gridded close-ups.
