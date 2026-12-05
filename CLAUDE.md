# Synth Squad Super Software: working notes

Read this whole file at the start of every session. It is the memory of the project: everything below was agreed with Chris (the owner) over many sessions. The full design history is in `docs/DESIGN.md`, and the record of every released stage is in `docs/STAGES.md`.

## What it is and who it's for

Synth Squad is an animated pixel-art movie. This software is what the movie is made in. It also makes social media pieces, and later its characters, sets and scenes should go into a videogame.

It is one HTML file, `Synth Squad Super Software.html` (about 17 MB). It runs in a browser with nothing to install. There is one user: Chris, a professional pixel artist, who is also the director.

It has four roles. Each should be quick and easy, with minimal tweaking and fine control when wanted:

1. **Characters:** create, load and save a character. It has body types, heads, hair, faces, clothes, props, a named cast, random looks and four views (3/4 front, front, 3/4 behind, behind).
2. **Sets:** create, load and save a background set. Sets and props come from Chris's Crocotile 3D sets.
3. **Scenes:** create, load, save and animate scenes with characters and a set. They are mainly dialogue driven by pre-recorded audio, with lip sync from an offline speech pack (Whisper). Characters can also be acted live from a webcam (face tracking) and the microphone. The software works out camera coverage and a first edit from who is speaking.
4. **Export:** a rendered video with filters and captions for social media, or (planned) a DaVinci Resolve timeline with all the coverage.

Two standing requirements:

- One animation system for every character, whatever its size or shape.
- Everything exportable to a game engine eventually.

**The cast:** Frank, Roddy, Lauren, Darrick, Sophia, Charles and Timi. They are saved as presets inside the tool. **Shed is not a character** (Chris, 5 December): it is an alternate costume worn by Roddy, Frank, Charles, Timi and Lauren (the "Shed" tee, waistcoat and rolled sleeves in the art). Their original drawings are kept in `cast_originals_2026-11-30/` (dated tool, character files and four-view pictures).

## Chris's quality bar and how he likes to work

- **Professional pixel-artist and rigger quality, with no mistakes.** Chris judges everything by eye against his original drawings. Hold yourself to that.
- **Ask before deciding anything that is genuinely his call:** a look, a trade-off, anything that could reasonably go either way. Use multiple-choice questions with a recommended option first. Don't ask about things with an obvious default; decide, and say what you decided.
- **No patches.** Fix problems at the source, from first principles. Never add a special case for one character.
- **Measure by program, never by eye.** Compare pixel rows and counts of before and after before deciding anything.
- **"VERY close to the originals, but err on the side of simple."** Where a garment's character lives in hand-drawn detail, wear Chris's original drawing on the new body; don't rebuild it from rules. Generated jackets were rejected as "too simplified and flat" for this reason.
- **Find the root cause before fixing (Chris, 5 December).** When the same kind of defect keeps reappearing with new triggers, stop fixing symptoms: work out from first principles why it happens and replace the heuristics with one simple rule. Don't run round after round of fixes and reviews on one problem.
- **Test in proportion to the change.** A small fix gets a quick check. A character or body change gets the full test set (see below). Look at the pictures as well as the numbers.
- **Test everything before handing anything over.** Check the delivered file is the one that was tested.
- **No silent regressions.** If something that worked is now broken, say so plainly.
- **Preview before big visual changes.** Anything that changes the outline or look of every character gets a before-and-after picture first, and is released only after Chris has seen it.
- **Keep every release as a rollback.** Before git this was done with stage folders. Now each release is a git commit with a tag (see Releasing).
- **Backward compatibility doesn't matter**, except that the cast presets must always load.

### How to update Chris

- Plain English. No jargon, no code or internal names in messages unless he asks. Short and bottom line first.
- Lead with the outcome. Then what changed, what you checked and how, anything still wrong, and any decisions that are his (each with your recommendation).
- Show, don't describe: send a before-and-after picture for anything visual, enlarged so single pixels can be judged. Label columns plainly (e.g. "original | before | now").
- Use tables when comparing several things. Don't recap every step taken.
- Never claim something works without having checked it in this session.

### Working with sub-agents (Chris asked for this)

Act as a chief of staff: plan the work, hand each job to a sub-agent with the most suitable model, check every result yourself, and bring Chris his decisions. Always name the model when starting a sub-agent (otherwise it inherits the session's model).

| Role | Model | Use for |
|---|---|---|
| Lead artist and rigger | Fable | Art and rig judgement: body shapes, shading, anything where the look is at stake |
| Senior builder | Opus | Builds with a clear spec; independent reviews |
| Fast builder | Sonnet | Small tool changes, buttons, tidy-up |
| Runner | Haiku | Quick lookups, doc entries |

- Give each sub-agent a self-contained brief: point it at this file, state the job, the hard requirements (what must stay pixel-identical), what to deliver (a picture, a report) and whether it may release (usually not).
- **Check its work yourself before reporting:** test numbers, file checksums, and look at the pictures.
- Once per round, have a fresh reviewer that hasn't seen the work check every cast member and a spread of random looks. This caught a real defect on five cast members.
- Sessions can be cut off (container restarts). Have long jobs keep progress notes in `wip/<topic>/` on their branch so a successor can continue.

## Art rules (the design doc is the authority)

- **Light:** one light, top left. Each part is shaded down its right side. An overhang drops a row of shade on what is below it.
- **Colours:** shade is 20% darker and outline 35% darker, along the colour's own ramp (`shadeCurve`, `rig2Tone`). Never invent colours.
- **Lines:** the outer outline stays. Any line inside the figure uses the softer inner-line tone.
- **No pillow shading and no banding.**
- **Tone indices** in the body pack: 0 clear, 1 main, 2 shade, 3 line, 4 inner line, 5 highlight, 6 woven-pattern tone.
- **Far limbs:** at 3/4, the far limbs are drawn slightly darker (`farShade`, 6%).
- **Soft edges on rotated limbs don't matter:** the art is shown at high resolution. Don't chase them.

## How the code is organised

Everything runs from the repository root. Build scripts use paths relative to the root.

| Path | What it is |
|---|---|
| `template3.html` | The tool's source: all the app code, plus the embedded body pack (`const RIG2_PACK = ...`). |
| `build2.py`, `post.py`, `gen3.py` | Build steps. They bake the art sheets (`out/*.png`, `layout2.json`), then write one HTML file with every sheet, the prop database, the sets, face tracking and the body pack embedded. |
| `release.py` | Builds the delivered tool into `dist/`. This is the only thing that writes it. |
| `cleanup/rebuild.sh` | Quick build. Writes only the test build, `tests/browser/new_test.html`. |
| `tools/mktest.py` | Turns a built tool into the test build (and `new_ws.html`, which opens in Workshop mode). |
| `catalog.json`, `defaults.json`, `edits.json`, `fixes.json`, `names.json`, `layout_v3.json`, ... | Art catalogue, slot defaults and baked fixes, read by the build. |
| `*.png` in the root (`skin`, `hair`, `mouths`, `tops`, `bottoms`, `accessories`, ...), `edits/`, `bodies/`, `pixel_keep/`, `out/styleguide.png` | Hand-drawn source sheets and redrawn pieces. |
| `propdb.json`, `builtin_sets.json`, `setsheet.png` | Prop database and built-in sets, from Chris's Crocotile sets. |
| `facetrack/` | MediaPipe face landmarker, embedded for live face acting. |
| `speech/` | Builds the offline speech pack (`.sspk`, Whisper base.en). The model files go in `speech/model/` and are kept out of git (see `.gitignore`). |
| `mannequin/` | **The new body generator** (Python). `landmarks.py` is the one table of body rows. `mann5.py` draws the body art, `rig.py` cuts parts and sets joints and pivots, `wear.py`/`garments.py` make the clothes, and `pack.py` writes `body_pack.json`. Read `LANDMARKS.md` and `PIVOTS.md`. Checks are in `mannequin/checks/`. |
| `art/`, `chars/`, `cleanup/`, `tools/`, `perf/` | Art pipeline and helper scripts used to make and repair the sheets. |
| `frank/`, `frank2/`, `lauren/`, `timi/`, `charles/`, `darrick/`, `roddy/`, `v4/` | One-off scripts from bringing each cast member in. Their large parsed-art caches (`*.pkl`, about 2 GB, parsed from Chris's layered master files) are not in git or the backup; they are rebuilt from the master files if ever needed. Some of these old scripts still contain workspace paths from before the move; they are not part of normal work. |
| `proposal_child/` | Scripts behind the children's body proposal pictures. |
| `tests/` | `tests/fit_check.sh` (fit checks) and `tests/browser/` (the browser test suite and render scripts; see Testing). |
| `docs/DESIGN.md` | The design document: purpose, art rules, decisions log, every stage. Copied from the Claude Doc, which stays the live version. |
| `docs/STAGES.md` | One paragraph per released stage, 3q to 5b. |
| `AGENT_BRIEF.md` | The detailed technical brief for the new body: key functions, traps and history. Read it before touching the new body. |

### The new body (the current project)

The new body (`puppet.rig2 = 1`) sits beside the old hand-drawn body. On branch `feat/new-body-default` (not yet released) it is the default for every character: `defaultPuppet()` carries `rig2: 1`, a file with no `rig2` opens on it, and an explicit `rig2: 0` keeps the old body; the stage button reads "Old body: off/on" (see `wip/new-body-default/NOTES.md`). Before that, the button was "New body: on/off" and the old body was the default. It is a generated mannequin with generated clothes. Chris's original drawings are worn on it for jackets, shoes, and the cast's own tops, sleeves and trousers.

- **Bodies:** regular, thin, big and pregnant, each at regular and short height. Short is a real body of its own.
- **One table of rows:** each body has one landmark table (`mannequin/landmarks.py`), and no other file may contain a body row.
- **Changing the generator:** after any change, the regular-height entries of the pack must stay byte-identical unless the change is meant to alter them (`mannequin/checks/gate.py` compares with the last commit).

Read `AGENT_BRIEF.md` "Known traps" before editing. Two to remember:

- Never put a `//` comment in the middle of a JavaScript expression. It has silently disabled code twice.
- Turn auto-blink off before comparing two builds pixel for pixel. Blinks are timed by the clock and shift random looks.

## How to build, run and test

Needs Python 3 with Pillow and NumPy, and Node 22 with Playwright 1.63 and Chromium (`npm install`, then `npx playwright install chromium`; in Claude's cloud sessions both are already installed).

| What | How |
|---|---|
| Regenerate the body pack | `cd mannequin && python3 pack.py`. Then embed it: replace the text between `const RIG2_PACK = ` and `;\nfor (const B of Object.values(RIG2_PACK))` in `template3.html` with `mannequin/body_pack.json`. |
| Generator checks | `cd mannequin && bash gate.sh`, plus `python3 checks/kids.py`, `python3 checks/ankle.py` and `python3 checks/dryrun_shift.py` |
| Quick build | `bash cleanup/rebuild.sh` |
| Syntax check | `cd tests/browser && node perr.js new_test.html` |
| Run it | Open `tests/browser/new_test.html` (or the delivered file in `dist/`) in a browser |
| Quick renders | `cd tests/browser/lg && node run.js r2e.js` (other scripts: `r2o.js` cast on today's body, `rnd3.js` random looks, `jpose.js` posed, `tops.js`, `jk.js`, `slf.js`, `arm0.js`). Another build: `HTML=file:///path/to.html node run.js <script>.js` |
| Full test set | `bash tests/run_all.sh` (about 30 to 40 minutes; don't rebuild while it runs). It runs everything below and prints PASS or FAIL. |

What the full test set checks:

- the 30-section browser suite (0 FAIL, no section crashing, and its whole output identical to `tests/browser/reference/suite5.log` once the known noise below is masked; until 5h this compared only lines with "flags", which no section prints, so it compared nothing);
- the code round-trip (37 true);
- the version check (0 false);
- fit checks on 300 random characters and every garment on every body ("all passed"; since the new body became the default they run on the new body);
- the template draft check ("errors []"; it runs on the old body, the only one that wears drawn template pieces, and prints the new body's numbers for the record).

Known noise:

- A few back views differ by some pixels in the back of the head between two runs of the same build.
- One random fence piece name (`chainlink_mid` / `chainlink_mid_alt`), the package and scene file sizes by a few bytes, timings in ms, the camera after 60 wheel notches and after a drag (`cam_t`), and `restDiff/poseDiff` (194/512 on the old body) vary from the reference. `run_all.sh` masks exactly these.
- The fit checks can report a few "middle changes between body types" faults when the machine is busy (two test runs at once): rerun them alone before believing them.

## How to package and deliver a release

**Git is Claude's job (Chris, 5 December).** Chris isn't a git user and only makes the final decisions (looks, trade-offs, whether to release). Claude does all the engineering in git and GitHub by ordinary best practice and doesn't ask him about it: branches, pull requests, merges and tidying. His OK is still needed on the look of anything visual before it's merged as a release.

How the repository is kept:
- `main` is always the last release plus finished notes. Never force-push or rewrite it.
- The session's own branch carries the current work. A sub-agent works on its own short-lived branch, and Claude merges its result into the session branch.
- Everything goes into `main` through a pull request that Claude opens and merges. Use a merge commit; don't squash release history.
- Findings worth keeping (notes, reports, pictures, small scripts) go into `wip/<topic>/` and are merged with the work. Abandoned code is saved there as a `.patch` file. Never leave knowledge only on a branch.
- Once a branch is merged or its findings are saved in `wip/`, delete it. Only `main` and the live session branch should remain.

1. Work on a branch (one per batch of changes). Commit as you go. Bring it into `main` through a pull request that Claude opens and merges (squash or merge commit; never rewrite `main`).
2. Run the full test set and look at the pictures. For anything visual, show Chris a before-and-after and wait for his OK.
3. Build the release: `python3 release.py "<what changed>"`. This writes `dist/Synth Squad Super Software.html`. Then run `python3 tools/mktest.py` and check the test build matches what was tested (only the `BUILD_ID` date stamp may differ).
4. Merge to `main`, then tag the commit, e.g. `git tag release/5c-children` and `git push --tags`. The tag is the rollback. (On 2 December this cloud session's GitHub access refused tag pushes with HTTP 403. If that happens, don't work around it: ask Chris to add the tag as a GitHub Release on that commit, and note the commit id in `docs/STAGES.md`.)
5. Send Chris the HTML file with a short plain-English note of what changed. In Claude sessions, send it as a file. Optionally attach it to a GitHub Release for that tag.
6. Add a short entry for the release to `docs/STAGES.md`, and to the design doc (Claude Doc `c5788e0e-57b6-4390-9558-f9f5edc7feed`, node `eaf1ceba-b2c5`) if that connector is available.

## Security and licence rules

- **The repository is private.** Keep it that way.
- **Never commit passwords, API keys, tokens or other credentials.** None are needed. The tool runs offline.
- **Never commit personal photos, personal audio or other private files.** The pictures in the repo are the project's own art. Chris has OK'd the cast art (including `roddy/Roddy_Master.psb`) and the test dialogue `tests/browser/dlg.wav` being in this private repo.
- **Keep large third-party binaries and built outputs out of git** (see `.gitignore`). The speech model (`speech/model/`) is in the backup zip.
- **Third-party parts embedded in the tool:** MediaPipe face landmarker (Apache 2.0), Transformers.js and ONNX Runtime in the speech pack (Apache 2.0 / MIT), and Whisper base.en weights (MIT). Keep their notices if the tool is ever distributed.
- **No licence for the project itself has been chosen,** so it is all rights reserved by default. Ask Chris before adding one or making anything public.
- **No other security or licence rules have been agreed.** If something comes up, ask.

## Decisions made (don't reopen without Chris)

- **Cast clothes:** the cast's tops, jackets, trousers and shorts are worn as Chris's original drawings, in their original colours, with their soft inner lines kept. Generated characters wear generated clothes. A dress stays generated.
- **Jackets and shoes** are always the original drawings, on every character.
- **Sleeve fits** are regular and baggy only. Stripes should be a pattern, not a sleeve type.
- **Shoulders:** they slope (`SHOULDER_SLOPE`), and tops taper 1 pixel each side at the waist.
- **Shins and calves** are not tapered ("tapered calves look weird").
- **Short height** is its own body, shaped as Chris drew Frank: stocky, chin into shoulders. Clothes are made on it. Shorts and minis end at mid-thigh, the flared skirt keeps its hem width, and the trouser crease starts just above mid-thigh.
- **Sophia's dress line** sits under the arms.
- **The far leg at 3/4 behind** is one step darker than the original drawing. The near leg overlaps 2 pixels more at 3/4. (Both reported; neither was overruled.)
- **Children:** teen is the short thin adult body. Child is about 80 rows (3 heads) and small child about 62 rows (2.3 heads), on bodies of their own. They keep the adult head drawing, come in regular and thin builds only (no big, no pregnant), and the small child has no neck. Long hair and the hijab are allowed to be wider than a child's shoulders for now. Generated basic clothes come first, then jackets and originals.
- **Soft edges on rotated limbs** are accepted.
- **From behind (4 December):** no beard shows from behind; long hair hangs to the collar as long as in the front view; a scarf band covers what it wraps; 5e's cut-and-heal code stays (simpler rebuild dropped).
- **New body finish (5 December, 5g):** the pregnant belly comes forward, not out to the sides (a soft under-belly curve from the front, a plain back from behind, trousers and skirts under the bump); a held prop follows the hand's drawing at every height, on both bodies; ankles show above low shoes and trousers go over boots; 1-2 px seam dots where the new body meets a piece are closed, including between two shoes, but a hole drawn in a piece is never touched.
- **Cast review (5 December):** bare shins keep a gap, calf and ankle shape as in Chris's drawings, on every character including children (still not tapered); Roddy's jacket back stays clean (no tee strip or waist skin); bare shoulders keep their outline; a colour's far side at 3/4 is a step darker along its own hue, so warm blacks stay warm and whites stay white; only true greys take the cool shade.
- **Neckwear from behind (5 December):** decided by the kind of piece, never measured from the front drawing: wraps show as one band on the base of the neck (a bandana's knot hangs over the collar); cords and anything that hangs in front don't show; nothing shows on Short and Teen, where the head covers the neck.
- **Swapping a piece (4 December):** a hand nudge and colour setting belong to the piece they were made for; picking another piece resets them.
- **Children in the tool (3 December):** jackets hidden on Child and Small child (Teen keeps them), and the sleeves then take the top's colour; children always use the new body; a plain generated child shoe with the outline as dark as the original shoe drawings; no collar, turtleneck or hood on children until drawn for child shoulders; random looks on children never pick facial hair, grey hair or make-up (hand-picking still allowed); a short, thin character counts as Teen.

## Where things stand (5 December 2026)

- **Last release:** stage 5i (5 December): the new body is the default for every character; the old body stays one click away ("Old body" button, saved with the character; a random look keeps the character's body). Before that, 5h (bare shins shaped as drawn, far-side colours keep their own hue), 5g (props in the hand, pregnant belly, small defects, Fit menu), 5f (neckwear from behind), 5e, 5d and 5c. Details in `docs/STAGES.md`.
- **Next jobs (Chris agreed, 5 December):** (1) speed: the new body draws about 3x slower than the old one (a 4-character scene previews at about 5 frames a second instead of 15; the time is spread over canvas work, garbage collection and despeckle); (2) Spine export on the new body (it still exports the old body's pieces: its list `restItems` is taken before `rig2Items`; needs a design, since the slots change); (3) pieces drawn on the Workshop template are not worn on the new body. Notes in `wip/new-body-default/NOTES.md`. The cast sheets Chris signed off are in `wip/cast-5h/`.
- **Dropped:** the simpler rebuild of 5e's back-of-head code (Chris, 4 December; findings and the abandoned code in `wip/nape-piece/`), and the symptom fix for neckwear (replaced by 5f; in `wip/neckwear-fix/`).
- **Known, not fixed (Chris chose to leave them, 5 December):** from behind, 1-4 px notches where neck meets collar on some turned heads; the slit between the legs at 3/4 (from the agreed leg overlap); worn shade left on Timi's waistcoat when her arms go up (today's body does the same). Also: at 3/4 a prop in the far hand is drawn over that hand on both bodies; 11 single dots between hair pieces at 3/4 on some random looks.
- **Tags:** this cloud session can't push git tags, and creating a GitHub Release from here was refused (5 December). Still missing: `release/5d-nape-band` (de6f382), `release/5e-beard-back` (fab1eec), `release/5f-neckwear-back` (f2df3d9), `release/5g-new-body-finish` (54da824), `release/5h-cast-review` (cd3a11e), `release/5i-new-body-default` (the 5i release commit on `main`). Chris adds them by hand, or allows Claude to create releases.

## Ideas parked (later, unless Chris raises them)

**New body**
- Ripped trousers.
- Prints and painted pieces.
- Patterned tops.
- Drawn back art for busty tops and cast tees.
- Roddy's collar pixels.
- Two shoe pairs a pixel off-centre from behind.

**Small defects left (Chris chose to leave them, 5 December)**
- The slit between the legs at 3/4; worn shade on Timi's waistcoat with raised arms; neck notches from behind (see Where things stand).

**Wider tool**
- DaVinci Resolve timeline export.
- Caption file.
- Social formats (9:16, square).
- Game-engine export.
- Filters over the palette.

**Open questions for Chris** (from the design doc)
- Final on-screen size and delivery resolution.
- Which social formats matter.
- Which game engine.
- Which Resolve version.
- Parts of the tool he never uses.
- What is slow or annoying today.
