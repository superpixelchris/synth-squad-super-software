# Beard-back: second independent review (branch fix/beard-back @ 4180f75 vs main de6f382)

Reviewer: fresh, had not seen the work. Builds made here with `bash cleanup/rebuild.sh` from each commit (perr clean on both).
Auto-blink off, caches cleared before every shot, each shot drawn 3 times. Own seeds (777001 + 31·part). Tools: `wip/beard/review2_tools/`.

## Verdict: PROBLEMS (not OK to release as is)

The fix does what it set out to do for the beard/jaw block, and the colour-sharing part is clean, but it introduces a
new, repeatable defect: **long hair from behind is cut short above the collar on long-chin heads, leaving background
slits beside the neck** (Sophia long, Tied). It hits Sophia's own head with Sophia long hair on an ordinary top.
The cast presets themselves are fine.

## Code review

No bug found in the mechanics. Checked by instrumenting the live functions over every render below (7,000+ draws):

| Check | Result |
|---|---|
| Second pass of viewCollarBack (viewItems0, then viewBack2Dress) | every second pass found the earlier `napeCut` with matching place and size; merge misses 0 |
| Back-of-head piece flipped when cut | 0 |
| Piece reaching viewCollarBack without its skin mask (falls back to colour) | 0 |
| Piece reaching viewBackHeadMatch without its skin mask | 0 |
| Memo key | includes `napeCut.sig`; no stale result seen (two runs of the branch: 0 pictures differ) |
| `cut()` uses `hairF` declared after it | only called later; fine |
| Exports (`EXPORTING && TPL_RAW`) | head match skipped exactly as on main; the nape cut still applies as on main |
| Today's body vs new body | both paths go through the same two functions; changes are identical on both (Charles, Frank, random looks) |

Notes (not defects): `viewBackHeadMatch`'s replacement head piece carries no skin mask, harmless today because nothing
cuts after it. The hairback trim reads pixels as drawn and then clears `flip/clip`, which is correct; a swaying hairback
(posed/animated) would be trimmed at its rest place, not checked here.

## Renders and counts

| Set | Pictures (per build) | Differ | Front / 3/4 front differ | New enclosed holes |
|---|---|---|---|---|
| Cast: 7 presets × both bodies × Regular, Short × 4 views | 112 | 12 (Charles 8, Frank 4; back views only) | 0 | 0 |
| Random looks: 170 looks (Regular, Short, Teen, Child, Small; both bodies) × 4 views | 680 | 45 | 0 | 4 pictures (rnd1_32, rnd2_32, rnd3_09 ×2) |
| Colour sweep: 3 heads (Jowly, Cleft, Oval) × 15 hairstyles × 7 skins × hair 1 and 3, behind + 3/4 behind (+front once per group) | 1,350 | 262 | 0 (of 90) | 23 pictures, all 1 px (see below) |
| Long-hair sweep: 15 long/tied styles × all 16 heads × Regular(2 bodies), Short(2), Teen, Child, Small; skin 5 / hair 3 (no colour shared); behind + 3/4 behind | 3,360 | 456 | n/a | 116 pictures (Sophia long, Tied only) |
| Repeat run of cast + random looks on the branch | 792 | 0 (no noise) | | |

Skin/hair colours that share a palette colour (found by program from the drawn pieces, all 56 pairs): **skin 1 + hair 2 (2 colours)
and skin 3 + hair 4 (1 colour)** (1-based, as in the tool; indices s0h1 and s2h3 in the file names).

**Colour independence (the main claim of round 2): passes completely.** For every sweep picture, the same look with
skin 7 (shares nothing) was mapped skin-index for skin-index and compared over the head rows: branch 0 of 1,080
pictures differ in shape or colour; main 108 (46 in shape). So hair sharing a skin colour is no longer cut, holed or
recoloured. The 23 one-pixel "new holes" in the colour sweep are either on the sharing pair only (main filled them by
the colour accident; the same hole is on main for every other skin) or Jowly + Sophia long on Small child (all skins:
part of defect D1).

Changes above the collar line: only in sharing-pair looks (skin 1 + hair 2), e.g. the ears on dark skin with dark hair
(rnd3_12 rows 24-29, rnd2_14 rows 38-43, rnd5_27 rows 38-45): the inner ear now takes the skin's middle tone as on every
other skin. Correct, and part of the intended fix.

## What is right (checked at 6-12x)

- Charles: regular rows 36-41 (≈85 px), short rows 50-52 (≈35 px), both bodies: the grey jaw-shaped block is gone, his
  white collar shows. Frank rows 40-41: the orange stripe under the nape is gone, neck shows.
- Bandana / scarf looks (rnd3_27 rows 37-42, rnd2_12 small rows 80-82, rnd5_20 rows 37-39): the block goes, the knot shows.
- Afro, Bob, Coils, Ponytail, Rattail on long-chin heads: the jaw block under the nape goes, neck shows to the collar.

## Defects

**D1. Long hair cut short above the collar, background slits beside the neck (new, every skin).**
Sophia long on long-chin heads (Aged, Darrick, Frank, Frank lined, Jowly, Lauren, Pointed, Sophia):
Regular rows 40-41 (both bodies, behind 9-12 px of hole, 3/4 behind 6-8 px), Child rows 65-66 (3-6 px), Small rows 83-84 (1-4 px).
The bottom of the hair curtain loses its last 1-2 rows over a width of 9-14 px, so the curtain ends in a flat line with a
1-row slit of background between it and the top, closed off by the hanging curl; the nape shows taller.
On main the curtain reaches the collar. Worst: `lh_Sophia-long_Sophia_regular_r1_4`, `lh_Sophia-long_Darrick_regular_r0_3`.
Cause: below the collar line the head match now grows hair only where the FRONT has hair; on a long chin the front has
face there, so the back curtain is not continued down. The rule is right for short hair (it removes the block) but wrong
for a curtain of long hair that should cover the nape side to side.

**D2. Tied hair: 1-row slit either side of the strand (new).**
Tied on Darrick, Jowly, Lauren, Pointed: Regular rows 40-41 (up to 12 px), Child, Small child rows 83-84 (rnd2_32 behind: 4 px slit
under the right lock), Teen rows 50-52 (rnd3_09: Long head, Bandana, 3/4 behind 6 px, behind 9 px, plus a stray pink
bandana pixel on the neck). Same cause as D1: the neck is narrower than the nape the strands frame, and nothing fills between.
The previous review's "enclosed slit beside the neck" (rnd2_26) is fixed for its case but this class remains.

**D3 (minor). Curly on Aged, Regular, behind, row 40:** a 3-px step at the bottom right of the hair becomes a 1-px jag.

Neither D1 nor D2 touches the cast presets. Chris's call whether D1/D2 block release; my recommendation is to fix first:
below the collar line, keep growing hair where the back's own hair curtain sits on both sides of the nape (the long-hair
window the head match already knows, `longCol`/`keepLong`), rather than only where the front has hair.

## Picture

`review2.png`, 6x, each row main | branch | changed (magenta): D1 ×2, D2 ×3 (Tied Darrick, rnd3_09 3/4 behind, rnd2_32 behind),
then two correct cases (Charles regular new body, behind; rnd3_27 bandana).
