# New body as the default: progress notes

Branch `feat/new-body-default`, from `main` cd3a11e (release 5h). Job: every character opens on the new body (`puppet.rig2 = 1`); the old body stays a per-character choice.

## What changed (template3.html)
- `defaultPuppet()` carries `rig2: 1`. A new character, every cast preset (`presetPuppet` starts from it), every random look made from a name (`lookFromName`, crowds) and the built-in cast entries in the library (`ensureBuiltins` re-snapshots untouched built-ins when the template changes) are on the new body.
- `applyPuppet`: `rig2: obj.rig2 === 0 || obj.rig2 === false ? 0 : 1` (was `obj.rig2 ? 1 : undefined`). An explicit 0 is kept (and saved again as 0); no field at all opens on the new body. Child sizes are kept unless the file says 0.
- Three internal reference bodies keep the old body explicitly (`rig2: 0`), so they measure exactly what they did in 5h: `tplRegion` (Workshop: the body a drawn template piece is cut onto its bones by), the Workshop guide's joint dots, and the asset check "fit at rest" (today's arm and sleeve drawings judged on the body they were drawn for).
- The toggle: the stage button now reads "Old body: off / on" and lights up only when the old body is in use; the Advanced slider is "Old body" (0 = new body). Same `setRig2`, still refused on child sizes.

## Saved files
- 5h saved `rig2: 1` (new body), `rig2: 0` (switched off in that session), or nothing. "Nothing" meant either "never chose" or "chose the old body, then the file was loaded and saved again" (5h's loader dropped a 0 to `undefined`). That case cannot be told apart: such a file now opens on the new body.
- Look codes are the difference from the default character, so the same rule follows: an old code with no rig2 opens on the new body; a code with 0 keeps the old body; codes made now carry 0 for an old-body character.

## Pixel checks (auto-blink off)
- Cast (7) x 4 views and 12 seeded random looks, body forced old and forced new, same drawing order in both builds: 152 of 152 identical to 5h (`scratchpad cmp/render_nod.js`).
- With a different drawing history (default shot first) 1-3 pictures differ in rows 23-26 (back of the head, known noise) and Frank 3/4 behind rows 39-42 differs between first and later draws inside 5h itself: history-dependent, pre-existing.
