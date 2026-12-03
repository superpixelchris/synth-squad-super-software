# 5c successor notes (agent 2, started 14:35 Dec 2)
wip_5c_partial/ = frozen copy of agent 1's partial edits (do not touch, except this file).
Live files == wip at start. Reference clean = stages/5b_child_trunks_ankles/.
## Status log
- [14:40] Read diffs of generator (landmarks/mann5/rig/pack/wear/gate/dryrun/wear_gaps): principled, building on it. NOT yet verified.
- [14:45] VERIFIED generator: pack.py reproduces wip pack byte for byte; all 8 adult entries == 5b (full dict equality); gate/kids/ankle/wear_gaps/dryrun_shift(3) pass. Pack 2,549,543 bytes (5b 1,930,785). Next: review template3.html diff vs 5b.
- [14:55] Found agent 1's scratch: scratchpad/c5 (idrun.sh TAG HTML, idcmp.py, idnoise.py, compose.py, pic.js; id/ has prev,A,B,C renders). build_C == new_test.html == live template. Identity prev vs C: cast OK except known back-head noise; BUT 14 random looks differ because agent 1 'fixed' dk0 in rig2Items (a 5b bug: long-sleeved made top takes the long HEM's ribbing/buttons, drawn below a hip hem). Brief demands 80 looks identical -> DECISION: keep 5b lookup on adults, correct lookup on drawn sizes only, report to user. TODO: apply, rebuild, rerun identity, review kid renders, randomizeLook, full suite, picture, snapshot, brief.
- [15:10] Applied: dk0 kept as 5b on adults (kid-only correct lookup); socketSize only for drawn sizes (5b short prop fault kept, reported); randomizeLook picks only builds the size has. Built -> scratchpad/c5/build_D.html. Running identity (idrun.sh D), then kid audit, full suite, picture (compose.py edited), snapshot, brief.
- [15:30] IDENTITY PROVEN for build_D (md5 24f1cb93f3f1): scratchpad/c5/idrun3.sh (caches cleared before each shot = no back-head noise) + idcmp3.py prev D: 1312/1312 identical, 0 errors, 80 looks == looks.txt. Next: kid audit, UI checks, full suite, picture, snapshot, brief.

## Moved into git (2 Dec, 16:40)
This branch holds the live files as they were when the second agent was stopped: `template3.html`, `mannequin/*.py`, `mannequin/body_pack.json`, `mannequin/checks/` (incl. `wear_gaps.py`). The note above says identity was proven for build_D at 15:30; work after that (kid audit, UI checks, full suite, picture) was NOT done. `wip/5c/scratch/` holds that agent's helper scripts exactly as left; they still use the old workspace paths (`/tmp/claude-0/...`, `/home/claude/rig`), so fix paths before running them.
Next: diff against main, rebuild (`bash cleanup/rebuild.sh`), rerun the identity check and the full test set, review the child renders, then the picture for Chris.

## Agent 3 (3 Dec), branch wip/children-5c-2
- [02:10] Branch = fix/scene-render-crash (main + pinholes fix) merged with origin/wip/children-5c: clean, pinholes fix kept.
- [02:20] Generator verified: pack.py reproduces the committed pack byte for byte; gate (all 8 adult entries byte-identical to main), kids, ankle, dryrun_shift(3), wear_gaps pass.
- New identity harness in wip/5c/id/ (idrun.sh TAG HTML OUTDIR; idcmp.py OUTDIR A B): cast 8 x today/new x regular/short x rest/pose x 4 views, 80 seeded adult looks x 4 views (+posed, +today's body). Reference = main built from `git archive main` in the scratchpad.
- Chris's decisions (3 Dec): generated child shoe (Child, Small child) in the chosen shoe colour; jackets hidden on Child/Small child (control greyed); children stay on the new body (toggle disabled for child sizes, child size turns it on); children wear generated clothes.
