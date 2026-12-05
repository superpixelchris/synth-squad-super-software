# Synth Squad Super Software: brief for any agent picking up work

Read this whole file before doing anything. You have no memory of earlier work; this is it.

## What this is
One HTML tool for making pixel-art movies: characters, sets, scenes, export. The current project is the **new body** (a per-character switch, `puppet.rig2`): a generated mannequin and generated clothes that sit beside today's hand-drawn body. The user is a pixel artist and judges everything by eye against the original drawings.

## The user's standing rules
- Pro pixel-artist quality. No mistakes. If a decision is genuinely the user's, stop and report it to the chief of staff; do not guess.
- No patches: fix at the source, from first principles.
- "VERY close to the originals, but err on the side of simple." When a garment's character lives in hand-drawn detail, wear the original drawing on the new body (jackets and shoes do this); do not rebuild it from rules.
- Measure by program, never by eye: print pixel rows of old vs new before deciding.
- Backward compatibility does not matter, except cast presets must load.
- Keep every stage as a rollback.

## Shading rules (design doc is the authority)
- One light, top left. Each part is shaded down its right side. Overhangs drop a row of shade.
- Tones: shade 20% darker, outline 35% darker, on the colour's own ramp (`shadeCurve`, `rig2Tone`). Never invent colours.
- The outer outline stays; any line inside the figure is the softer inner line (tone 4).
- Tone indices in the pack: 0 clear, 1 main, 2 shade, 3 line, 4 inner line, 5 highlight, 6 woven-pattern tone.
- No pillow shading, no banding.

## Where things are
- `/home/claude/rig/template3.html` : the tool's source. Key functions: `rig2Items`, `rig2Own`, `rig2Img`, `rig2Tone`, `rig2Overhang`, `rig2Outline`, `rig2Worn`, `rig2Far`, `farShade`, `jacketClip`, `shoeClip`. Trousers of any length with `customShades` on the hips slot are worn as their original drawing too (`rig2Own('trs')`; shorts to their hem, the body's own leg below it, thigh gap cut on the inner side: see 'Trousers worn as their original drawing' in `rig2Items`). A top or sleeves with hand-picked shade colours on the slot (`customShades`) is worn as its original drawing (`rig2Own`; in `rig2Items` see `ownTopImg`, `bodyClip`, `sleeveClip`, `topClip`, the shoulder join, the elbow cloth and the speck rule); every other top is generated; a dress stays generated. A worn drawing in the artist's own colours (jacket, top, sleeves with `customShades`) keeps every tone as drawn: `rig2Worn` passes it through the tool's own line and light pass (`despeckle`) worked out on the new figure (`rig2Drawn` says which pieces); a jacket tinted from one colour takes the body's tone rules there instead. On the short new body a worn forearm sleeve is cut at the body's elbow in `elbowSplit` (`hDrawnY` = where the row map puts the drawing's own elbow, one row higher).
- `/home/claude/rig/mannequin/` : the generator. `mann5.py` (body art), `rig.py` (parts, joints, pivots, `side_shade`, `SHOULDER_SLOPE`), `garments.py`, `wear.py` (tops, sleeves, trousers, skirts, dress, bust, details), `pack.py` (writes `body_pack.json`). `PIVOTS.md` records the pivot standard.
- **Landmarks and heights** (`mannequin/landmarks.py`, explained in `mannequin/LANDMARKS.md`): ONE table says on which row each part of a body sits (shoulder 42, armpit 52, bust 58, waist 65, waistband 71, hip 82, crotch 84, knee 97, ankle 111, floor 117 ... on the regular body). No other file contains a body row: `mann5.py`, `rig.py`, `garments.py` and `wear.py` write every row as a landmark, a landmark plus a few rows, or a span between two landmarks (`lm.bust-2`, `range(lm.armpit+2, lm.waist+3)`). A function gets the table from the body's parts (`p.lm`, pivots in `p.piv`: `landmarks.Parts`) or as its first argument `lm`; there is no global "current body". A height (`landmarks.HEIGHTS`) is a row map of the regular figure: short takes out rows 54, 55, 69, 87-90, 103-105 and drops the head 14. `rig.parts_rest(body, view, height)` takes those rows out of the whole limbs and trunk FIRST, then cuts the figure at that height's own joints; every garment is then MADE on that body from its own table (`landmarks.SHORT`). Nothing drawn is ever resized or cut to another height in the generator. Each pack entry carries `cut`, `head`, `joint` (row of each of the tool's joints), `lm` and `piv` beside `order`, `dx`, `jx`, `parts`; the tool reads the height of the new body from them (`hMap`, `rig2Short`, `hJointY`), and `heightFit` still fits worn original drawings with that row map. Today's body uses the tool's own `HEIGHT_CUT`. Checks: `mannequin/checks/` (`dryrun_shift.py`: move the figure and the table K rows, everything must follow; `cmp_short.py`: compare the short entries of two packs).
- **Children (round in progress).** Stage `5b_child_trunks_ankles` (snapshot, NOT released, the user sees it first; picture `/home/claude/child_trunks_ankles.png`): the user approved 5a's shapes in principle and asked for softer trunks (done as a sloped shoulder line: `mann5.KID` `top` and `arm_slope`; the trunk's sides below the shoulder are still 5a's and lie under the arms from the front: if the user wants more, that is the open question) and for the ankle shade specks to go on every body (done in `rig.whole`: a foot is shaded down the side of the whole leg; the pack and the embedded pack in `template3.html` differ from 4h only in 92 foot pixels, `checks/cmp_ankle.py`; `checks/ankle.py` guards it). Small child: no neck, builds regular and thin only, hair wider than the shoulders accepted. Before it, stage `5a_child_bodies_bare` (snapshot, NOT released): the bare child and small child are bodies drawn by rule in the generator (`mann5.kid_build`, tables `landmarks.CHILD` / `SMALL`, `rig.parts_rest(body, view, 'child'|'small')`, builds regular and thin), explained in `LANDMARKS.md` section 8 and `PIVOTS.md`; check `mannequin/checks/kids.py`. They are NOT in `body_pack.json` or the tool yet: `pack.py`, `wear.py`, `garments.py` and `template3.html` are 4h's. Picture `/home/claude/child_bodies_proposal.png`, source `/home/claude/rig/proposal_child/` (`comp.py` puts the tool's own head, hair and hat layers on a generator body; `heads.js` exports those layers from the test build). Approved by the user: teen = the short thin adult body, child about 80 rows, small child about 62, adult head unchanged, generated basic clothes first.
- `/home/claude/rig/stages/<stage>/` : rollbacks (template3.html, mannequin *.py, body_pack.json, tool.html) and `README.md`. Latest released: `5b_child_trunks_ankles` (2026-12-02, delivered md5 `fb999e70c04ba74bf30a7cf5da24f082`): ankle specks fixed on every body; the children's bare bodies (child, small child; regular and thin) are in the generator but not yet in the pack or the tool. User approved the child shapes as in 5b.
- Design doc: Claude Docs node `eaf1ceba-b2c5`, project `c5788e0e-57b6-4390-9558-f9f5edc7feed`. Append an entry for every released change.

## Build, embed, test, release
1. Regenerate the pack: `cd /home/claude/rig/mannequin && python3 pack.py`
2. Embed it into the template (Python): replace the text between `const RIG2_PACK = ` and `;\nfor (const B of Object.values(RIG2_PACK))` with the contents of `mannequin/body_pack.json`.
3. Quick build: `bash /home/claude/rig/cleanup/rebuild.sh`. It writes ONLY the test build (`/tmp/claude-0/sp/new_test.html` and `new_ws.html`); it never touches the delivered tool. (`gen3.py` now needs its output path as an argument and has no default; `rebuild.sh` gives it a scratch file and `tools/mktest.py <file>` turns that into the test build.) Syntax check: `cd /tmp/claude-0/sp && node perr.js new_test.html`.
4. Quick renders: `cd /tmp/claude-0/sp/lg && node run.js <script>.js` (another build: `HTML=file:///path/to.html node run.js <script>.js`). When comparing two builds pixel for pixel, turn auto-blink off first (`$('autoBlink').checked = false`): a blink is timed by the clock and also draws from `Math.random`, so it changes the eye rows and shifts seeded random looks. Useful scripts: `r2e.js` (cast, new body), `r2o.js` (cast, original), `tops.js`, `jk.js` (jackets), `slf.js` (sleeves), `jpose.js` (posed), `rnd3.js` (random looks, all bodies), `arm0.js` (bare).
5. Full test set (background, do not rebuild while it runs):
   `cd /tmp/claude-0/sp && rm -f t_done.txt && (bash suite.sh > suite_r2.log 2>&1; (cd au && node code_t.js | grep -c true) > t_code.txt 2>&1; (cd gl/t && node ver_t.js | grep -c false) > t_ver.txt 2>&1; bash /home/claude/rig/tests/fit_check.sh /tmp/claude-0/sp/new_test.html 300 > t_fit.txt 2>&1; node tpl_t.js > t_tpl.txt 2>&1; echo done > t_done.txt) > /dev/null 2>&1 &`
   Pass means: 30 sections and 0 FAIL in suite_r2.log, flags identical to the scratchpad `suite4.log`, t_code 37, t_ver 0, "fit checks: all passed", "errors []".
6. Snapshot a stage folder, add a README line, then release: `cd /home/claude/rig && python3 release.py "<note>"`. This is the ONLY thing that writes the delivered tool, `/home/claude/Synth Squad Super Software.html`. Afterwards `python3 tools/mktest.py` (no argument) remakes the test build from the delivered tool, which it only reads; copy the delivered tool into the stage as `tool.html`.

## User decisions on record (do not reopen)
- Soft, blended edge pixels on rotated limbs do not matter: the art is shown at high resolution. Do not pad pieces or chase off-palette counts from rotation.
- Cast tops, jackets and trousers keep their original drawings and colours on the new body (inner lines stay the soft tone).

## Known traps
- Never put a `//` comment in the middle of a JS expression: it has silently swallowed code twice.
- `itemPix(it)` is already mirrored and clipped; do not flip again.
- Take limb shade from the whole limb, not one piece: pieces end in round joint discs.
- Small fixes get a quick check; character or body changes get the full test set.
- `RIG2_DX` (the new body's joint offsets) is set near the END of `drawPuppet`, so everything earlier in the next draw (`elbowSplit`, `elbowSkin`, anything calling `jointRest` before `rig2Items`) sees the PREVIOUS draw's offsets, possibly another character's or view's. It is harmless only because no offset before that point has a row part that differs between draws (the elbow has none: the short elbow's row is in the pack's `joint`, read by `hJointY`, not in `jx`). Never put a per-height or per-view row offset for the elbow into `jx`.
- Some back views are not repeatable from run to run in the same build (a few pixels in the back of the head, rows 23 to 28 at regular height): when comparing builds, draw three times with a short wait between, and rerun the same build to tell noise from change.
- A new pack field must go BESIDE the old ones: the regular-height `order`, `dx`, `jx` and `parts` are compared byte for byte against the previous stage.

- When comparing two PNGs with PIL, never use `ImageChops.difference(...).getbbox()` on RGBA images: it ignores pixels whose alpha did not change, so a colour-only change reads as "identical". Compare the arrays (`numpy`: `(a != b).any(2)`).
- A worn drawing's shade from the light pass is worked out at rest (as on today's body): when an arm is lifted, the pixel or two of shade it dropped on the jacket stays on the jacket.
- Pieces made by `rig2Img` are cropped tight, so when a piece is turned the canvas smooths its outer edge (a column of blended colours along a slightly turned arm); today's arm drawings have a clear column beside them and turn crisp. (Review finding F4's dress line over a moving arm is fixed in 4h: `add:dressfit` now lies under the arms in the pack order.) Changing the blended edge would change every posed frame of the new body: the user has decided it does not matter.
- `mannequin/checks/gate.py` compares the regular-height pack with the latest stage (5b, not released; against 4h only the ankle shade pixels of the bare foot pieces differ). Against 4g only the place of `add:dressfit` in the f/q `order` differs; against 4f or earlier also the upper-sleeve pieces (the shoulder cap).

- **Two legs per body (5h).** Garments are made on the straight clad leg (`Parts.worn`), the body shows the shaped bare leg (`mann5.shin`, see
  LANDMARKS.md "The bare shin"). Make anything worn from `p.worn(...)`, never from `p['calves..']`, or hems and shoes will follow the narrow shin.
  In the tool, leg pieces are placed through `legQ` (the drawn stance); a leg piece read straight from `V.parts` is where the pack puts it, not
  where it stands on this character.

## How to report back
Say what you changed, what you measured, what you verified and how, and anything you were unsure of. Do not release unless the brief you were given says to.
