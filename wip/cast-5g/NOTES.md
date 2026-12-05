# Independent cast review of release 5g (branch review/cast-5g, from main 54da824)

Reviewer had not seen the 5g work. Nothing fixed, nothing released.

## What was rendered
- Build: `bash cleanup/rebuild.sh` on 54da824; template3.html md5 7604d1b4 (the 5g tested template); test build md5 f165fa6e (renders also repeated on an earlier rebuild of the same source: identical apart from known back-of-head noise, Frank and Charles behind, 8 and 17 px, rows 24-42).
- `tools/cast.js`: 7 presets x today's body (rig2 0) and new body (rig2 1) x 4 views, at rest, auto-blink off, each view drawn 3 times. Frank and Timi are Short in their presets, the rest Regular.
- Framing: today's body matches the originals pixel for pixel (0 px) except Frank and Charles behind (the agreed 5e back-of-head change) and Timi's face (the original was captured mid-blink). So the renders are at the originals' scale and position.
- `tools/rnd20.js`: 20 random looks (seed 52025) on both bodies, 4 views.
- For history: the same cast renders on the 5f and 5b sources (template3.html swapped in and rebuilt, then restored). The new body's cast pictures differ from 5b only by a few pixels (Sophia's shoes and shoulder, 2-35 px; Roddy 1-4 px; back-of-head noise). Every defect below was already there at 5b. None is a 5g regression.

## Outputs (out/)
- `cast_vs_originals.png` (6x, one row per cast member, original | today's body | new body for each view) and `cast_<Name>.png`.
- `metrics.md` / `metrics.json` (from `tools/metrics.py`): silhouette and colour differences against the original, by row band.
- `defects/`: crops at 6x, original | new body (random looks: today's body | new body).
- `random20_new_body.png`: the 20 random looks on the new body.

## Tools
cast.js, rnd20.js (run with tests/browser/lg/run.js from the output folder, HTML=file:///...); sheet.py, zoom.py (inspection strips with a difference map), metrics.py, crop.py + defects.json, rsheet.py.

## Findings
See the report handed back to the chief of staff (it is repeated here in short form).
1. Bare legs (Lauren, Sophia): below the knee the two shins join into one block. There is no gap and no calf or ankle shape. At the knee a 1-row skin bridge closes a 2x10 px hole between Lauren's thighs (front and behind). At 3/4 both legs read as one wide column. Sophia's heels show skin between the spikes of the shoe tops.
2. The far-side step turns near-blacks and near-whites blue: Darrick's far sleeve (46,39,36 to 33,37,44) and far shoe go navy, Sophia's far shoe goes blue-black, and Roddy's, Lauren's and Timi's far white sleeves and soles go pale blue. Cause: shadeCurve's grey branch (chroma < 0.03) gives every low-chroma colour the SHADE_COOL hue instead of keeping its own warm hue.
3. Roddy from behind and at 3/4 behind: the pink tee and the skin in the gaps of his worn jacket are gone (filled by the sleeve and arm). Today's body and the original show them.
4. Random looks: on a sleeveless top or vest, the top's red line pokes 1-2 px out above the far shoulder at 3/4 front and behind (looks 5 and 13, of 20).
5. Random look 9 at 3/4 behind: the far sneaker is missing and brown ankle skin shows beside the near shoe.
6. Darrick's feet: a red cape pixel between the near heel and sole at 3/4 front; a 1 px stray at row 117 at 3/4 front and behind (the heel spike shortened).
7. Sophia at 3/4 front: one detached hair pixel at the right shoulder (45,54).
8. Sophia from the front: the shoulder line is a row higher (row 42) and closes the small background gap between her hair and her shoulders.
Agreed or designed (not counted as defects): the 3/4 body is "properly turned" (3 px narrower: near side 2 px in, far side 1 px), far limbs a step darker, near leg overlap and slit at 3/4, no beard from behind, Charles's scarf band, Sophia's generated dress and Lauren's generated shorts, neck notches from behind (Roddy at 3/4 behind), Timi's waistcoat shade, shoulder slope.
