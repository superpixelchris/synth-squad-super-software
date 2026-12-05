# Far-side colour at 3/4 (branch fix/far-colour, from claude/vibrant-planck-tbe43p a13b319)

Defects D2a-d of the cast review (wip/cast-5g/): on the new body at 3/4 the far side of near-blacks and near-whites turned blue.
Not released, not merged, dist/ untouched.

## Cause
`shadeCurve` (template3.html) has two branches with a hard switch at colour strength (OKLCH chroma) 0.03:
- below 0.03 the colour's own hue is thrown away and the shade is a fixed grey tint (chroma 0.014 at the cool hue, 265 degrees);
- at 0.03 and above the shade follows the colour's own hue along the palette ramps.

So a warm black of strength 0.012 and a warm brown of strength 0.032 get opposite shades (measured: 70,60,50 -> 53,56,64 blue; 90,70,60 -> 83,63,54 warm).
`farShade` steps every pixel of a far limb through `shadeCurve`, so every weak colour on the far side picked up the cool tint.

Callers of `shadeCurve` (all checked):
| Caller | What it makes | Bodies |
|---|---|---|
| `shadesOf` | shade, dark/outline and highlight of every tinted sheet piece (today's body tints, clothes, hair, and the starting tones of the new body's clothes) | both |
| `rig2Tone` | the new body's clothes: shade (20%), line (35%), inner line, woven tone | new |
| `farShade` | the far-side step at 3/4 (6% darker) | new |

## Rule (one, continuous)
The shade is always the colour's own shade (own hue along the ramps), plus the grey tint weighted by `g = max(0, 1 - C / tint)^2`,
where C is the colour's strength and tint is the tint's own strength (0.014). Added in the colour plane (OKLab a, b).
- C = 0 (a true grey): g = 1, the result is exactly today's cool shade (same code path, byte-identical).
- as C rises the tint fades, squared, so the colour's own hue leads from about C = 0.005;
- at C >= 0.014 (the colour is as strong as the tint) the tint is gone. No new constant: the fade ends at the tint's own strength.

It is written in `shadeCurve` itself (`shadeCurve(hex, own)`), and used by the far side (`farShade` passes `own = true`).
Every other shade and line keeps today's behaviour: `const SHADE_OWN_ALL = false`. Setting it to `true` applies the rule to all shading (see the decision below).

Continuity, measured (tools/swatch.js: strength swept 0 to 0.04 in steps of 0.0005 at six lightness/hue pairs; largest change of the far colour
between neighbours beyond the change of the input, OKLab):
| lightness, hue | 5g | now |
|---|---|---|
| dark, warm | 0.041 | 0.004 |
| dark, cool | 0.015 | 0.001 |
| mid, warm | 0.042 | 0.002 |
| mid, green | 0.033 | 0.002 |
| light, yellow | 0.066 | 0.004 |
| light, pink | 0.026 | 0.001 |
(0.004 is one 8-bit rounding step; 5g's jump is the threshold at 0.03.)

Sample colours, far step (5g -> now):
| colour | 5g | now |
|---|---|---|
| 46,39,36 Darrick's sleeve | 33,37,44 | 42,35,32 |
| 29,25,22 Darrick's line | 20,23,29 | 26,22,20 |
| 250,249,244 the cast's white | 225,229,239 | 230,230,224 |
| 244,244,238 Darrick's white | 220,225,234 | 224,225,217 |
| 192,203,220 the white's own blue-grey shade (strength 0.027) | 182,186,195 | keeps its own blue |
| 42,42,42 exact neutral (Sophia's shoe) | 35,38,45 | 35,38,45 (unchanged, by the decision) |
| 255,255,255 pure white | 231,235,245 | 231,235,245 (unchanged) |
| strong colours (strength >= 0.03) | | unchanged |

## Measurements (auto-blink off, each view drawn 3 times)
Builds: 5g source (template3.html md5 7604d1b4, test build b4c14abb) against the fix (template3.html f88647f0).

Pictures changed, 5g -> now (tools/render.sh + tools/diff.py; cast = 7 x 2 bodies x 4 views, random = 100 looks, seed 71203, x 2 bodies x 4 views):
| set | body | 3/4 front | front | 3/4 behind | behind |
|---|---|---|---|---|---|
| cast | new | 4 of 7 (368 px) | 0 | 4 of 7 (616 px) | 0 |
| cast | today's | 0 | 0 | 0 | 0 (*) |
| random | new | 77 of 100 (3693 px) | 0 | 77 of 100 (3772 px) | noise only (*) |
| random | today's | 0 | 0 | noise only (*) | noise only (*) |

(*) the known back-of-head noise: 16-22 px on a few back views, on a different set of pictures each run. The 5g build rendered twice differs from itself
the same way (Frank behind 8 px; looks 31, 36, 46, 47, 82). No outline pixel changes anywhere.
The cast pictures that change: Darrick, Roddy, Lauren, Timi. Frank, Charles and Sophia are pixel-identical.
Every changed pixel on the new body at 3/4 front (8449 px, cast and random) carried the grey tint in 5g (chroma <= 0.0155) and keeps its lightness (largest change 0.002).

Far-side pixels against the original drawings (tools/farmask.js + tools/fardist.py; far pixels = those the step changes; weak = strength < 0.03 before the step;
distance in the colour plane, OKLab x 100):
| character | view | weak far px | to the original: 5g | now | hue moved by the step: 5g | now |
|---|---|---|---|---|---|---|
| Roddy | 3/4 front | 118 | 0.93 | 0.95 | 0.82 | 0.38 |
| Roddy | 3/4 behind | 309 | 1.66 | 1.10 | 1.65 | 0.28 |
| Lauren | 3/4 front | 78 | 1.93 | 1.14 | 1.76 | 0.41 |
| Lauren | 3/4 behind | 88 | 1.92 | 1.13 | 1.78 | 0.40 |
| Darrick | 3/4 front | 116 | 2.54 | 0.25 | 2.46 | 0.17 |
| Darrick | 3/4 behind | 130 | 2.48 | 0.18 | 2.42 | 0.11 |
| Sophia | 3/4 front | 55 | 2.28 | 2.28 | 1.40 | 1.40 |
| Sophia | 3/4 behind | 44 | 3.17 | 3.17 | 1.42 | 1.42 |
| Timi | 3/4 front | 56 | 1.86 | 1.32 | 1.82 | 0.38 |
| Timi | 3/4 behind | 75 | 1.89 | 1.25 | 1.73 | 0.36 |
Frank and Charles have no weak far pixels. The comparison with the original is pixel for pixel on a body 3 px narrower, so it carries placement noise
(Roddy at 3/4 front); "hue moved by the step" compares each pixel with itself without the step and has none.
The remaining 0.3-0.4 on the whites is the residue of the tint at strength 0.007 (g = 0.27).

## Decisions for Chris
1. **Sophia's far shoe is unchanged (35,38,45).** Her shoe colour is an exact neutral grey (42,42,42), and the decision says true greys take the cool shade.
   The same holds for a pure white (255,255,255) picked in the tool. If he wants exact neutrals to stay neutral on the far side too, the rule would be
   "the far side never borrows the tint" (one line); the cool tint would then live only in the shade and line.
2. **The same hard switch still shades every weak colour on the near side and on today's body** (shade 20%, line 35%): a warm black piece picked in the
   tool gets a blue shade and line. Applying the rule everywhere (`SHADE_OWN_ALL = true`) was measured and NOT done:
   | set | body | pictures changed (of 28 / 400) | pixels |
   |---|---|---|---|
   | cast | today's | 4 (Frank and Roddy, front and 3/4 front) | 78 |
   | cast | new | 11 | 1062 |
   | random | today's | 243 of 400 | 32,395 |
   | random | new | 277 of 400 | 32,387 |
   It would break "today's body matches the originals pixel for pixel" for Frank and Roddy, and it goes against Chris's own whites: he draws
   a warm white (250,249,244) with a cool blue-grey shade (192,203,220). Recommendation: leave it (far side only), as built.

## Files
- `out/before_after.png`: Darrick, Sophia, Roddy, Lauren, Timi at 3/4 front and behind, original | 5g | now at 6x, and the swatch strip.
- `tools/`: render.sh (cast + 100 random looks of a build), rnd100.js, diff.py, farmask.js, fardist.py, farcols.js, swatch.js, sheet.py, run_in.sh.
  They need `NODE_PATH` set to a Playwright install if the repo has no node_modules.

## Full test set (bash tests/run_all.sh, once, on the committed source)
ALL PASSED: suite 30 of 30 sections, 0 FAIL, no crash, flags identical to the reference; code round-trip 37 true; version check 0 false;
fit checks all passed (300 characters); template draft check errors [].
- template3.html md5 f88647f0f9f26f9023644a1807e15dbe
- test build tests/browser/new_test.html md5 4239dfb77c69a2ea9ab04394666e3123 (the cast and random renders above were made on an earlier build of the same
  source, md5 a6deff0a; the two differ only in the BUILD_ID stamp, 14 bytes)
- wip/far-colour/out/before_after.png md5 below in the hand-back report.
