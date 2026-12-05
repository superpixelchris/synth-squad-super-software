# Small cast findings on the new body (branch fix/cast-small, from a13b319)

Job: the nine findings D3 to D9 of the independent cast review (`wip/cast-5g/`). Reproduce each by program, find the cause, fix by one rule, or bring
a decision. Nothing released, nothing merged.

## Result in one table

| Finding | What the program shows | Cause | Outcome |
|---|---|---|---|
| D4a, D4b: 1-2 px of the top stand out at the far shoulder (3/4 front and behind) | The made top's body is 1 px (regular, pregnant) or 2 px (thin, big) longer on the shoulder row than on the row below, with background under it, above the bare far arm | The pack keeps one top body per hem, and turned it "runs on" at the far shoulder to meet the far sleeve. With no sleeve the run-on is left standing | **Fixed** by rule (below). 10 of 100 random looks change, in both 3/4 views |
| D4c: random 13 at 3/4 behind | 4 px of the top between the vest and the arms; today's body shows 11 px of it in the same places | The top seen in a vest's armhole, as the drawings show it | Not a defect. Unchanged |
| D3a: Roddy from behind, pink strip gone | Today the tee is 1-2 px wider than the jacket on one side and lies over the sleeve (40 px of pink). On the new body a worn top shows only inside the jacket's outline (`ownTopImg`) | A rule of the new body, made on purpose | **Decision for Chris**, recommend leaving it |
| D3b: Roddy at 3/4 behind, skin beside the jacket gone | Today 9 px of bare torso stand between the far sleeve and the jacket at the waist. On the new body the far arm sits 1 px further in (the agreed turn) and the body shows only inside the worn top (`bodyClip`) | The agreed 3/4 turn plus a rule made on purpose | Same decision, recommend leaving it |
| D7: Roddy at 3/4 behind, skin beside the neck | Today's neck at 3/4 behind is 6 px wide (columns 37-42), the new body's is 10 (36-45, the 3/4 front neck mirrored). Roddy's tee neckband from behind is drawn 8-10 px wide for the narrow neck, and his hair is 6 px wide there: 7 px of neck show beside them | The pack's neck at 3/4 behind is the 3/4 front neck mirrored | **Decision for Chris** (changes every character at that view). Recommend leaving it |
| D5: random 9 at 3/4 behind, far sneaker and ankle | The far shoe is whole and sits 2 px nearer the near shoe: 3 px of it show instead of 5. Two rows of ankle show between the hem (row 111) and the low shoe's opening (row 114) | Both agreed: the 2 px leg overlap at 3/4, and 5g's "ankles show above low shoes" | Not a defect by the decisions on record. Unchanged |
| D6a: Darrick 3/4 front, red pixel between heel and sole | The shoe's drawing is identical, 2 px further in (the agreed leg overlap). The gap under its arch now lies over the cape's hem: 1 px of cape shows through it | The agreed leg overlap; a hole drawn in a piece is never filled (5g) | Unchanged. Mentioned to Chris |
| D6b: Darrick 3/4 behind, heel shortened | The same shoe, 2 px further under the cape: 3 px of heel show instead of 7 | The agreed leg overlap | Unchanged |
| D8: Sophia 3/4 front, loose hair pixel | The hair drawing is the same on both bodies. Its tip at (54,45) used to rest on the far arm; the far arm is now 1 px further in (the agreed turn), so the tip touches the hair only by its corner | The agreed 3/4 turn | Unchanged |
| D9: Sophia front, shoulder line a row higher | The skin starts on row 43 on both bodies. Today's drawing has no outline along the top of the bare shoulder; the new body has one, on row 42 (the shoulder row, where every top's line is) | The new body's outline rule | **Decision for Chris** (body shape). Recommend leaving it |

So: one real defect with one cause (D4), fixed. Three findings are rules or shapes of the new body that differ from today's on purpose (D3, D7, D9): they
are Chris's call. Four follow from decisions already on record (D5, D6a, D6b, D8).

## The fix (D4)

Rule: a top with no sleeves is worn without the far-shoulder run-on that was made to meet a sleeve.

- Generator: `wear.top(..., far=False)` makes the body without the run-on. `pack.py` compares the two bodies and stores, in a new field `bare` on
  the `q` and `qback` views (beside `parts`, which is untouched): `cut`, the run-on's pixels, and `top`, the body's own line and shade against them.
  The four hems give the same result (asserted). A dress has no run-on.
- Tool (`rig2Items`): when the top has no sleeves (`wear.top === 'none'`) and is not a dress, the body is cut by `bare.cut` and `bare.top` is laid
  over it (piece `top:top+bare`), clipped by a jacket like the body.
- Every body, height and child size gets it from its own shapes. No character, garment or pose is named.

## Checks

- Pack: every existing entry byte-identical to the base (`checks/gate.py ../.work/pack_before.json`, i.e. the pack at a13b319: "ALL ENTRIES OF THE
  REFERENCE: byte-identical"). NOTE: plain `gate.sh` compares with the local `main`, which in this checkout is still release 5c, so it reports the
  two pregnant entries as different. That is 5g's belly, not this change. `kids.py`, `ankle.py`, `dryrun_shift.py` pass.
- Pictures (`tools/render.sh`, `tools/changed.py`): cast x both bodies x 4 views (56) and 100 random looks x both bodies x 4 views (800), auto-blink
  off, each drawn 3 times.
  - Today's body: no change, apart from back-of-head noise (below).
  - Cast on the new body: no picture changed.
  - Random looks on the new body: 19 pictures changed, in 10 looks (5, 13, 27, 43, 64, 78, 81, 85, 87, 90), all at 3/4 front or 3/4 behind,
    1-7 px each, every changed pixel inside the far-shoulder box of that body, and no pixel added to any outline.
  - Noise control: the 5g build rendered twice differs from itself in 5 back views (Charles behind; looks 10 and 62; rows 23-27 or 37-41, 6-17 px,
    both bodies). Between 5g and now the same kind shows on Charles behind and look 71 (rows 24-27 and 37-41, both bodies). This is the known
    back-of-head noise.
- Full test set: see the end of this file.

## Evidence for the decisions

- `out/before_after.png`: one row per finding, original / today's body | 5g | now, at 6x.
- `out/roddy_arms_out_todays_vs_new.png`: Roddy with both arms lifted, from behind and 3/4 behind. On today's body the pink strip hangs beside the
  jacket with no line of its own, on one side only, and bare skin stands on both sides of the waist. On the new body the jacket's back is clean.
  This is why the two rules were made, and why bringing the strip back is not recommended.

## Decisions for Chris

1. Roddy from behind (D3a, D3b). Options: (a, recommended) leave the new body as it is: a clean jacket back, at rest and with the arms moving;
   (b) bring back the pink strip and the skin slivers exactly as the old pictures show them at rest: they then hang beside the jacket when an arm
   lifts, as they do on today's body.
2. The neck at 3/4 behind (D7). Options: (a, recommended for now) leave it: it shows on Roddy only among the cast (7 px of skin beside his hair);
   (b) make the new body's neck at 3/4 behind as narrow as today's (6 px instead of 10). That changes the neck, every collar and neckline at that
   view for every character (27 of 67 regular-height random looks show bare neck there), so it is a job of its own with a preview.
3. Bare shoulders from the front (D9). Options: (a, recommended) leave the outline along the top of the bare shoulder (it is the art rule, and
   where every top's line sits); (b) drop that line where the shoulder is bare, which opens the 1 px gap under Sophia's hair again and changes
   every bare-shouldered character.
4. Darrick's cape pixel under the shoe (D6a): leave (recommended; it is the cape seen through the arch), or say if it should go.

## Tools (wip/cast-small/tools)

- `who.js`: which piece paints each pixel of a box, for a cast member or a random look, on either body (`node who.js <build> Roddy b 18,38,62,86 1 52,50`).
- `pd.py`: pixel differences of two pictures in a box. `pk.py`: a pack piece as rows.
- `rnd100.js`, `render.sh`: the cast and 100 random looks of one build. `changed.py`: every changed picture between two renders, classified.
- `armup.js`: Roddy with the arms lifted. `ba.py`, `sheet.py`, `mk_ba.py`: the sheets.
- Working renders are kept outside git (`.work/` in the worktree); the scratchpad is shared between sessions and another job deleted files there.

## Full test set (run once at the end, on the build the pictures were made from)

`bash tests/run_all.sh`: ALL PASSED. Suite 30 of 30 sections, 0 FAIL, none crashed, flags identical to the reference; code round-trip 37 true;
version check 0 false; fit checks all passed; template draft check errors [].

```
5e3605ebbe935534fa8f267a42e5d601  tests/browser/new_test.html
48efcf137ef50f53244d3caaac51be46  template3.html
cefb907bff095ab543c5f042f8ca4674  mannequin/body_pack.json
94078848ae9385273e23f883a13b34c8  mannequin/wear.py
675bfb89bd50dbb15e28b3f0ec096bc4  mannequin/pack.py
a7821fefb317183a40b1f5680edc9491  wip/cast-small/out/before_after.png
```
(The test build is the one rendered for the pictures: the same md5 as `.work/d4.html`.)
