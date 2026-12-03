# Beard-back: fourth independent review (branch fix/beard-back, dee2144, against main de6f382)

**Verdict: problems. One real defect (D1), new to this branch: a Bandana on a Short or Teen character leaves a 1-row slit of background each side of the neck from behind. Everything else I looked at is right or explained. Not OK to release until D1 is fixed.**

Builds (test builds from `bash cleanup/rebuild.sh`, auto-blink off): main md5 4f803c71, branch md5 adef47a1. Syntax check clean, no page errors in any run.
Noise: every main picture rendered a second time: 0 of 8024 differ.

## Counts (my own seeds and samples; tools in review4_tools/)

| Set | Pictures | Differ | Front / 3/4 front differ | New enclosed holes |
|---|---|---|---|---|
| Cast: 7 presets x today's/new body x Regular/Short x 4 views | 112 | 12 (Charles 8, Frank 4) | 0 | 0 |
| Random looks: 240 looks (seed 424243+p*6971), all 5 heights, both bodies, 4 builds, 4 views | 960 | 73 | 0 | 0 |
| Hairstyle x head sweep: all 44 hairstyles + bald x all 16 heads, each at one Regular and one Short/Teen/Child/Small size, both bodies, mixed builds, 7 skins, 6 hair colours; back views + front on a third | 3840 | 779 | 0 | 1 (colour-sharing, see below) |
| Hair x covers: 44 hairstyles x 12 hats, 8 neckwear, Hood, Hood+Scarf, Beanie+Scarf, Cap+Bandana, Headphones+Muffler, Beard, Beard+Scarf; random head/size/skin | 2860 | 576 | 0 | 7 (all D1) |
| Posed: cast (new body) + 14 random looks (half forced to Buns/Topknot/Ponytail/Mohican/Updo/Rattail/Cornrows); arms out, head nod 7 degrees, one arm reaching | 252 | 21 | 0 | 0 |
| Neckwear focus: Bandana/Scarf/Muffler/Choker/Chain x 14 hairstyles x 6 heads x Regular/Short/Teen x both bodies, back views | 5040 | 1584 | (back only) | 132 (all D1) |
| Children with each of 11 neckwear vs none (10 hair/head pairs x Child/Small x regular/thin), back views | 880 | branch: 0 differ from none (main: 240) | | |

## Defect

### D1: Bandana on Short and Teen leaves a slit of background beside the neck
- Looks: any character at Short or Teen height wearing the Bandana, both bodies. Enclosed holes when side hair hangs past the nape (Bob, Feathered, Asymmetric, Textured: 132 of 672 Bandana Short/Teen pictures in the neckwear set, 33 per height/body; also 7 pictures in the covers set: Bob+Bandana/Sophia, Feathered/Asymmetric/Textured+Cap+Bandana). With no side hair (bald, Crew) the same row is an open notch either side of the neck. Regular height: 0. Scarf, Muffler, Choker, Chain: 0 at every height.
- View and rows: behind and 3/4 behind, row 51 (the row above the collar at Short/Teen). Behind: 3-5 px each side (e.g. Bob/Long/Short/new body: columns 32-35 and 44-48); 3/4 behind: 2-3 px each side.
- What: main drew a hair band there (the 5d-type band). The branch takes that band away, but nothing replaces it: the bandana from behind is only a 3-px grey stub on the centre of the neck at Short/Teen (at Regular the band and knot show properly), the collar starts a row lower, so the background shows through between the nape and the collar. Picture: review4.png, top block.
- Likely cause (from the diff, not traced): the bandana raises the cut (roundTop), the short body adds its sink (hSink) on top, so the nape is cut down to row 51 across the whole head width; the head match is then told not to grow anything there (`cut()` in viewBackHeadMatch), and what's drawn over it (the bandana stub and the collar rise) is narrower than the cut. On Regular there is no sink and the collar covers the cut rows.

## Doubtful (minor, Chris's eye)
- Small child: in a few back views (e.g. Bob/Jowly/Small, Asymmetric/Aged/Small, Darrick-swept/Jowly/Small) the nape's right side line now runs one pixel further down, leaving one dark pixel on the nape's bottom row just above the collar (row 83, column 43). It is the nape's own outline, not a stray colour; it reads as the neck's edge. Picture: review4.png, row "sw_Bob_Jowly_small".

## Checked and fine
- (a) Charles at Regular and Short, both bodies, posed: the grey jaw block is gone and his white collar shows. Frank rows 40-41 the same. Jaw/chin blocks of hair or skin colour are gone across the sweep (Aged, Jowly, Pointed, Frank, Frank lined, Lauren, Sophia, Darrick, Long heads at every height), and bandanas, scarves and mufflers show at the collar on Regular, including under a cap or with headphones.
- (b) Shape never depends on skin tone in the branch: every differing look I re-rendered on all 7 skins (28 looks) has an identical silhouette on every skin. Where branch and main differ on one skin only, the branch matches what main draws on every other skin. Note: the colour-sharing pairs are not only skin 1/hair 2 and skin 3/hair 4: skin 0 with hair 1 and skin 2 with hair 3 also share a colour. Those looks change in the crown and sides on that one pair (e.g. r4_1_07 Swoop/Round, Emo/Heart, Fringed/Frank, Topknot/Round: outline pixels go from dark to mid; Sophia long+Beanie+Scarf/Broad on skin 2: one left outline pixel). In each case main draws exactly the same on the other six skins, so it is a pre-existing head-match habit that main only avoided by the colour accident. Pictures: review4.png last two rows.
- (c) Long and tied hair: Sophia long 0 of 116 sweep/cover back views differ from main, Lauren long 0, and Sophia long 0 of 360 in the neckwear set. Tied changes only where a jaw block went (Aged at Regular and Small; children with a beard+scarf); outline pixels unchanged, no slit, no stray pixel, no hole. Curly on Aged keeps round 3's known 1-px nub (as reported before).
- Unusual hairstyles: Buns, Topknot, Ponytail, Rattail, Mohican, Updo, Cornrows, Afro, Hightop: only the band or jaw block under the nape changes; the tail of Rattail/Ponytail now runs down to the collar between the collar's rise. Hats over them (Beanie, Bobble, Cap, Flat cap, Docker, Skullcap, Headband, Headphones, Turban, Headscarf, Hijab) and Hood: nothing else moves.
- (d) Children: with and without each of 11 neckwear, 880/880 back views identical in the branch (main differs in 240).
- Today's body behaves as the new body. Posed: no new holes in my poses (arms out, nod, reach).
- Front and 3/4 front: 0 differ in every set.

## Code notes
- No bug found in the diff beyond D1. The hairback cut, the skin mask, the memo key (now with the FNV hash) and the two-pass long-hair rows read correctly. `kidWear` only covers the drawn sizes (Child, Small); Teen still raises the cut with neckwear, which is consistent with Teen wearing it, but is where D1 shows.

## How measured
review4_tools: rv4.js (cast, random, sweep, covers, posed; parts 0, 1-8, 10-17, 20-23, 30-31), nw4.js (neckwear focus), kid4.js (children with/without neckwear), skins.js and swskin.js (re-render a look on all 7 skins), drv.js/drv2.js (driver: `node drv.js HTML OUT PART script.js`, drv2 also passes `LOOKS`), cmp4.py (my own check: differences, rows, new enclosed holes against main, outer-edge pixels that stop being a line, new isolated dark pixels, lost opaque), hairedge.py (outer-edge losses in hair colours), skinchk.py (shape against skin tone), sheet4.py (main | branch | difference pictures).
