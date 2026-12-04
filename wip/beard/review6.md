# Beard-back: sixth independent review (fix/beard-back a5ab5d5, code d30a1d3, against main de6f382)

**Verdict: OK to release, with two things for Chris's eye first (A1, A2) and two minor notes (M1, M2).** I found no new enclosed hole, slit or lost outline in any rest picture, front and 3/4 front are identical to main in every set, the shape no longer depends on skin tone, and children draw the same with or without neckwear. The posed "holes" my checks flag are all half-transparent edge pixels of turned pieces (the accepted soft edge). Speed is unchanged.

Builds: `bash cleanup/rebuild.sh` on each, copied aside: main md5 3514efc2, branch md5 cd37e41d (only the build date differs from the builder's). `node perr.js` clean on the branch. No page errors and no `reportError` in any run. Auto-blink off. Every picture drawn three times on a plain 80x128 canvas, memos cleared before each (except the memo-order test).

## Counts (my own seeds and samples; tools in `review6_tools/`)

| Set (rv6.js part) | Pictures per build | Differ | Front / 3/4 front differ | New enclosed holes | Other flags |
|---|---|---|---|---|---|
| Cast: 7 presets x today's/new body x Regular/Short/Teen x 4 views (0) | 168 | 16 (Charles 12, Frank 4) | 0 | 0 | 0 |
| 240 random looks, seed 600011+P*104729, all 5 heights, both bodies; every 4th forced neckwear (all 15), every 5th a jacket, every 7th a Full beard (1-8) | 960 | 78 | 0 | 0 | 0 pinch; 2 stray (ringlet tips); 17 line (skin outline replacing the old hair outline, judged fine) |
| Outfit x neckwear x height: 28 tops, 14 jackets, 4 skirts x none/Bandana/Scarf/Muffler/Choker/Chain/Lanyard/Tie/Bowtie x 5 heights, half long hair, a third bearded (9-16) | 4400 | 1133 | 0 | 3 (all skin 0 / hair 1) | 1 pinch (Curly on Aged, Small: accepted); 17 stray (all skin 0 / hair 1); 220 line (sampled 40 by eye: the jaw's hair edge replaced by the nape's skin edge) |
| Those 139 flagged looks again on skin 3 | 308 | | | 0 new against main on skin 3 | branch shape identical on skin 3 in 308 of 308 |
| Skin: 36 looks x 7 skins, back views (19) | 504 | 208 | | 0 | shape depends on skin: **branch 0 of 72**, main 4 |
| Children: 48 looks x none + all 15 neckwear, some with jackets and hats (20) | 1536 | 511 | 0 | 0 | with/without neckwear: **branch 0 of 1440 differ**, main 186 |
| Posed, plain canvas: cast + Charles Short with Bandana + 12 random x tilt+/tilt-/nod/arms up/walk .2/.7/sit (17) | 600 | 96 | 0 | 5, all half-transparent (alpha 20-120) | 0 pinch, 0 stray |
| Walk cycle, 12 phases, behind and 3/4 behind: cast + 10 random with neckwear (22) | 408 | 84 | (n/a) | 8, all half-transparent (alpha 110-120) | 0 pinch, 0 stray |
| Memo order: 24 looks drawn cold, then after 3 other looks (and a tilt) without clearing (18) | 96 | | | | cold = warm except 4 pictures, the same 4 on main (known back-of-head noise) |
| Charles with/without beard and muffler, Roddy with a muffler (21) | 72 | | | 0 | |

All rest back and 3/4-behind pictures, absolute count: enclosed background in the branch but not in main: **0 pictures** (main-only: 13).

Checks (`cmp6.py`): hole = background the branch encloses that main does not; pinch = new background with figure within 2 px above, below, left and right (a slit or notch, open or shut); line = an outer-edge pixel lighter than the pixel inside it where main had a line; stray = a new pixel with at most one neighbour, or a new loose bit of 3 px or less.

## For Chris's eye

### A1. Charles from behind now shows his muffler, with two columns of neck skin at its right end
- **Look:** Charles preset (Muffler, Docker, Grizzled beard, Tufts), Regular, both bodies.
- **Behind:** the muffler band is cols 34-45. The nape shows at cols 46-47, rows 36-39, and 1 px at col 33, row 36. So the scarf looks a pixel off-centre on the neck.
- **3/4 behind:** a 3-px skin wedge to the left of the muffler, rows 36-39. That reads as the near side of the neck, which is fine.
- **Why it is new:** in main, the jaw-shaped grey block covered the muffler completely (it does even with his beard off). So no main picture shows where his muffler sits from behind. His preset's neckwear slot carries its own x (28). That is probably the offset, as Roddy's was in review 5 (D3).
- **Recommendation:** accept for this release, then check his muffler's placement from behind as its own small job. The branch only uncovers it.
- **Picture:** review6.png block A, rows 1-3.

### A2. Long hair now hangs to the collar from behind, over what main showed
- **Shaggy with a Full beard of the same colour, Busty scoop, Short, today's body:** main ended the hair at row 51 and showed the top's neckline. The branch runs it down to the collar (row 55) as one block.
  - It also drops main's horizontal shade lines inside the hair (rows 41 and 46). Those were a 5-row tiled banding, so this looks better to me.
- **Ringlets, Shed overalls, Regular:** the hair now comes 5 rows further down (to row 48) and covers the straps. The front view's ringlets reach the same row (48), so this matches the front.
- This is requirement (c) working, but it is a visible change on many long-haired looks.
- **Picture:** block A, rows 4-5.

## Minor (not blocking)

### M1. A legs-only pose changes the neck by 1 px against the rest picture
- With only the legs posed (Sit), 2 of 40 looks gain or lose 1 px at the neck's outer corner at 3/4 behind:
  - Charles Short with Bandana, row 50, col 30;
  - a Small random look, row 82, col 31.
- **Cause:** any turned piece sends the figure through `napeHealPosed`, which re-heals from the unhealed head. Its slit rule is written differently from `napeHeal`'s, so the two disagree by a pixel when the head has not moved.
- In an animation it is a 1-px pop when the legs start moving.
- **Picture:** block C (branch rest | branch sit).

### M2. In walks, a half-transparent edge pixel can end up enclosed
- **Charles, walk cycle:** 6 of 24 frames show it. Behind: row 41, col 48. 3/4 behind: rows 39-40, col 32.
- **Short random look (Longcoat, Scarf):** 2 frames, row 51, col 48.
- **What it is:** the turned collar rise's soft end pixel (alpha 110-120), now with the nape's edge pixel outside it. In main the same soft pixel sat on the outer edge. On a dark set it would show as a faint fleck that comes and goes with the stride.
- It falls under "soft edges on rotated limbs are accepted", so I only note it.
- **Picture:** block A, row 3.

## Timings (each build twice, nothing else running; ms)

| | main | branch |
|---|---|---|
| Cast picture, memos cleared | 64-71 | 66-74 |
| Cast picture, warm | 23.2-23.5 | 22.7-24.1 |
| Walk, behind, per frame | 25.4-27.9 | 26.6-26.7 |
| Walk, 3/4 behind, per frame | 29.7-32.6 | 31.4-32.4 |
| Walk, front, per frame | 18.7-21.3 | 18.3-19.8 |
| Held head tilt, behind, per frame | 23.9-26.3 | 25.2-25.8 |

Within run-to-run noise: no measurable cost.

## Code review

**Correctness:** I found no functional bug that shows in pictures beyond M1. Notes:
- **Two copies of one rule.** `napeHeal` (rest) and `napeHealPosed` (posed) implement the same rule twice, with different slit and pocket details. M1 is the visible result. Any future fix has to be made in both.
- **Posed memo key.** `napePoseMemo`'s key carries only the counts of `nape.px` and `nape.held`, not their contents, and not `napeShown`. It is safe today, because the head's rest canvas id (`cacheKeyOf(base)`) pins the head match's output, which pins the cut. But it is fragile if the cut ever changes without the canvas changing.
- **Flipped heads.** In viewCollarBack the cut's flip branch (`X = it.flip ? it.x + P.w - 1 - x : ...`) mirrors pixels that `viewPix` has already mirrored. It can't be reached today: the back of the head is never flipped (viewHeadBack and the 3/4 turn both set `flip: false`). Main has the same pattern for garments.
- **Children's neckwear.** `kidWear` duplicates knowledge held in `rig2Items` (children wear no adult neckwear) at an earlier stage of the pipeline. If the child rules change, the two must change together.
- **Raw drafts.** The heals skip `TPL_RAW`. A raw back-view draft from the draw-this-view editor keeps the cut nape empty, as main's colour cut did. It is not exercised by my sets, and the template draft check passed in the builder's full run.
- **Export.** Video and turnaround export go through `drawPuppet`, so they get both heals. The game-engine export isn't built yet.
- **Memos:** cold and warm draws agree (part 18). The memo sizes are capped (200, 200, 80).

**Patch or principle.** The parts are general: nothing names a character, garment or height. But the change is not one rule at the source. It is a cut that knowingly takes too much, followed by layers that give pixels back:
1. **Skin mask** (viewHeadBack records its skin; the cut and the head match use it). This is a true source fix for (b). Keep it.
2. **"Don't grow the front's non-hair below the collar line"** in the head match. This is a source fix for (a). Keep it.
3. **Long-hair rows** (`LR` second pass) and restoring the hair behind the head (`napeHid`). This undoes, on long-hair rows, what the cut just did to the hair behind the head: a patch on the cut.
4. **`kidWear`.** This compensates for neckwear being removed later in the pipeline: a sequencing patch.
5. **`napeHeal`, with its held/shut/slit fills** (1-2-row slits, 3-px skin search). This gives back whatever the cut took that nothing covers. It is general, but it is compensation, and its thresholds are heuristics.
6. **`napeHealPosed`.** The same compensation, again in posed space, with its own heuristics (the nTop margin, "a head pixel painted must not show twice", a second pocket fill). That's about 75 dense lines.

**A simpler formulation would do the same job.** Split the back of the head into two pieces:
- **its hair**, on the head's bone and above the collar in the drawing order, as now;
- **its nape (the skin mask)**, as its own piece on the neck's bone (torso), ordered just above the neck and below the top, jacket, collar rise and neckwear.

Then layering does (e) and (f) for free, at rest and posed, with no cut, no `nape.px`/`held` records, no `napeMove`, no `napeHeal` and no `napeHealPosed`. The head match keeps rule 2 and leaves the jaw region empty, and the nape piece shows wherever nothing lies over it. Steps 3 and 4 also go: nothing is cut from the hair behind the head, and a child's missing neckwear covers nothing.

I'd expect it to remove about 150 of the 187 added lines and the M1 kind of disagreement. The release can go ahead as it is (the pictures are right). I recommend this refactor as the next tidy-up, and before more nape rules pile on.

## How measured
`review6_tools/` holds all of this:
- `drv.js`: the driver, from review 5.
- `rv6.js`: parts 0-22, as listed above. `LOOKS=file.json` re-renders chosen sweep looks on another skin.
- `runall.sh`: renders every part on both builds.
- `cmp6.py`: my checks. `ls6.py` lists the flagged pictures.
- `skin6.py`: does the shape depend on skin tone.
- `kid6.py`: children with and without neckwear.
- `pair6.py`: the flagged looks on skin 3.
- `abs6.py`: absolute hole counts.
- `still6.py`: legs-only pose against rest.
- `time6.js`: timings.
- `zoom6.py`: the gridded main | branch | differ close-ups.
- `txt6.py`: a pixel dump as letters, used to read exact rows and columns.
