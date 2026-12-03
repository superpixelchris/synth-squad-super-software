# Beard-back: third independent review (branch fix/beard-back, 34bbb6c, against main de6f382)

**Verdict: problems (one small but real defect, plus one doubtful case). Not OK to release as is.**
The beard and jaw blocks are gone everywhere I looked, the front views are untouched, and hair sharing a skin colour is now handled consistently. But Sophia long on long-chin heads loses part of its outer outline (a gap in the outline at the bottom corner, 2 rows) and gains a stray dark pixel inside. That breaks the "outer outline stays" rule on a common hairstyle.

Builds (test builds, auto-blink off): main md5 938857a4, branch md5 0665e7ae, round-2 build (4180f75) md5 340b3024, for finding the cause. Syntax check clean.
Noise: every main picture rendered twice gave 0 differences over 2948 pictures.

## Counts (my own seeds and samples; tools in review3_tools/)

| Set | Pictures | Differ | Front / 3/4 front differ | New enclosed holes |
|---|---|---|---|---|
| Cast: 7 presets x today's/new body x Regular/Short x 4 views | 112 | 12 (Charles 8, Frank 4) | 0 | 0 |
| Random looks (seed 90210+p*7919, 180 looks, all 5 heights, both bodies, 4 bodies) x 4 views | 720 | 51 | 0 | 0 |
| Posed (cast both bodies + 48 random looks, a third forced to long or tied hair; arms raised, head tilted left 14 and right 15 degrees) x 4 views | 744 | 48 | 0 | 7 pictures (see below) |
| Long hair x hats, hood, neckwear (15 styles x 14 covers x 3 looks, 10 heads, 7 height/body, 4 skins, 6 hair colours; front on a third) | 791 | 310 | 0 | 0 |
| Sweep: Sophia long, Tied, Lauren long x 16 heads x 7 height/body, skin 5, front + back views | 1008 | 120 | 0 | 0 |
| Skin check: the 156 differing long-hair looks re-rendered on all 7 skin tones, back views | 2184 | | | |

Skin check result: in the branch, a back view's shape never depends on the skin tone (0 of 312 look-views; main: 36). For the 52 look-views where the branch differs from main on one tone only, the branch matches what main draws on every other tone (the colour-sharing fix works as intended). Same check on 3 random looks with dark skin (rnd1_05, rnd1_08, rnd1_15): main and branch identical on skins 1-6, differ only on skin 0.

## Defects

### D1 (defect): Sophia long on long-chin heads loses its outer outline at the bottom corner
- Looks: Sophia long hair on Aged, Darrick, Frank, Frank lined, Jowly, Lauren, Pointed and Sophia heads; Regular (both bodies), Child and Small. Not Short or Teen; not other heads.
  Sweep: 64 of 112 Sophia long back views differ, every one with the defect. Long-hair set: 17 looks (32 pictures).
- Views and rows: behind and 3/4 behind; Regular rows 40-41, Child rows 63-66, Small rows 83-84.
- What: the hair's dark outer outline on the outside edge (column 54 behind, 25-27 at 3/4 behind) becomes mid hair colour for 2-4 rows, so the outline has a gap at the bottom corner. A dark outline pixel appears inside the hair instead, 3-4 px in from the other edge (column 33-34 behind). On the child Frank head the edge of the nape window loses 4 outline pixels as well.
- Cause (measured, main -> round 2 -> branch): round 2 already lost these pixels (with holes there); round 3 refills them but takes colour from hairFrom, which maps the darkest tone to the dominant one. The round-3 fill block ("below the collar line, a row long hair runs through...") runs after the pass that restores a trimmed side's edge, so the refilled rows never get their edge back. It also paints the head piece over where the long back hair (hairback) lies, sampling texture rather than keeping that piece's own outline.
- Picture: review3.png rows 1 and 1b.

### D2 (minor): Tied loses 2-6 outline pixels on the hair edge beside the gap
- Looks: Tied on long-chin heads (lh_Tied_Bandana_Cleft_regular_r1 6 px, Tied_Scarf_Jowly_regular_r0 2 px, Tied_-_Darrick_regular_r1 2 px). Regular, both bodies.
- Rows 37-41, behind and 3/4 behind. The band of hair under the nape window loses its dark edge pixels where it meets background; the tail's dark line runs down through the band instead. Same cause as D1. Picture row 2.

### D3 (doubtful, Chris's call): slit beside the neck under Tied hair when the arms are raised
- prnd2_06_up (Child, Aged head, Tied, arms raised), behind row 65 (7 px) and 3/4 behind (1 px): a 1-row line of background between the nape and the shirt on both sides, enclosed by the raised sleeves. At rest the same gap is open to the side and reads fine. Main filled it with jaw-shaped hair. This is the same kind of case as round 3's note (Tied, Aged, head tilted). Picture row 3.
- Other "new holes" in the posed set are correct: Charles with arms raised (4 pictures, 10-16 px) is the background beside his collar, now enclosed by his arms (picture row 4); prnd1_04_up (1 px, row 40) is the corner between the neck and the collar's narrower top row, where main had a 5d-style hair band.

## Checked and fine
- Charles at every height, both bodies, posed and tilted: the beard block is gone and his white collar shows. Frank (rows 40-41) the same. No other cast changes.
- Bandana, scarf and muffler on long-chin heads: the band shows at the collar instead of hair. (Note: the bandana's grey is close to the grey I used as background in the pictures; it is opaque.)
- Hats: Beanie, Bobble, Cap, Flat cap, Docker, Skullcap, Headband, Headphones over long hair: only the area under the nape changes. Hood and Hood+Scarf: 0 of 166 back views change.
- Children and Teen: hair band under the nape removed, neck shows. Today's body versus the new body behave the same.
- Dark skin sharing hair colours: main's odd dark blobs and specks (rnd1_05, Ringlets on Long/Jowly/Lauren with darkest skin, Shaggy with headphones) are gone; the branch draws what main draws with any other skin.

## Pre-existing, not caused by the branch (for the record)
- Short body: hair that hangs to the collar (Pageboy over a vest, Flicked over a muffler) ends in a comb-toothed bottom row over the collar. Main draws it on skins 1-6; main only avoided it on skin 0 by the colour accident, so the branch now shows it on skin 0 too (rnd1_08). Picture row 5.
- Sophia long and Tied show a window of nape skin with hair below it from behind, on main and branch alike.

## Code notes
- viewBackHeadMatch: `cut` uses `hairF`, declared on the next line. Fine at run time (both are set before the first call), but the order reads like a bug.
- The memo key uses `napeCut.sig = top:n` (the cut's top row and pixel count), not the mask itself. Two different cuts with the same count would share a memo entry. Unlikely, but it is a count, not a hash.
- The round-3 fill block ignores pieces already lying there (`hbk` is used for the row's extent only), and it sits after the edge-restoring pass: see D1.

## How measured
review3_tools: r3.js (cast, random, long-hair x covers, posed), sweep.js, one.js, focus.js and lhskin.js (skin-tone rechecks), cmp3.py (differences, rows, enclosed holes), edge.py and edge2.py (outer-edge pixels that got lighter, i.e. outline lost), kcmp.py and fcmp.py (shape against skin tone), sheet.py, grid.py and tri.py (6-10x pictures), px.py (pixel dumps). Driver: drv.js HTML OUT PART script.
