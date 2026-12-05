# Teen / Short props above the hand: working notes

Branch `fix/teen-props`, started from `claude/vibrant-planck-tbe43p` (bb8ce37, release 5f plus notes). Not released, not merged.

## Root cause (found 5 December)

A prop is drawn with its grip point on a "socket": a spot set once on the regular body (right hand 53,82). `socketRest` in `template3.html` works out where that spot is on the figure being drawn, and `socketSize` is the part that follows the body's size.

1. **Height.** `socketSize` began with `if (!hDrawn()) return [0, 0]`: it only ran for Child and Small child. On Short (and so Teen) the socket stayed on the regular body's rows while the hand went down 7 rows. A comment in the code said so ("KNOWN FAULT kept in 5c"). The same fault is on **today's body** at Short height, and on every socket, not only the hands (keys on the hip sat 7 rows high too).
2. **Sideways (found by measuring, not reported before).** On the new body the drawn hand is moved onto the arm's centre line in `rig2Items` (the pack's `armR_hand` / `armL_hand`, per view). The prop was not moved with it, so on the new body at **Regular** height a held prop sat 1 pixel off the hand at 3/4 and 3/4 behind (and from the front on the thin body), compared with today's body.
3. **Children.** The socket followed the wrist joint by adult-hand distances (6 rows below the wrist), but a child's hand is the body's own smaller drawing (8 rows; small child 6 rows), so the grip sat on the hand's last row (child) or 2 rows below the hand (small child): the prop hung under the fist.

All three are one mistake: the prop's place was re-derived from joints and offsets instead of from where the hand's drawing actually is.

## The rule

**The grip is a spot in the hand's drawing. The prop goes wherever that spot of the hand goes.**

- `socketSize`: a hand socket moves with the hand drawing as the tool fits it to a height (the row map, the same one `heightFit` applies to the hand). Head and trunk sockets as before, now at Short too.
- `rig2Items` (the one place that knows where the new body's hand is in this view): for each hand it maps the socket from the box of the hand that came in to the box of the hand that goes out, keeps the move in `RIG2_SOCK` (as `RIG2_DX` is kept for joints), and moves a held prop by it. Same hand moved sideways = the same move. A child's own smaller hand = the same place in that hand, in proportion.
- `socketRest(id, bob, raw)`: `raw` is the spot before the new body's hand move (what the prop is placed by); without it the move is added, so the Workshop socket marker and the Spine socket points sit where the prop's grip is drawn (`sockcheck.js`: 160 of 160 agree).
- No size, build, view or character is named anywhere in it.
- Today's body is left exactly as it was (first line of `socketSize`: `if (!rig2On()) return [0, 0]`), because the brief requires it pixel-identical. Its Short height still has the fault. Removing that one line fixes it by the same rule (`todays_body_too.diff`, picture `out/todays_body_short_if_fixed_too.png`): a decision for Chris.

## Scripts here (run from the repository root)

- `run.sh <script.js> [build.html] [out dir]`: runs a browser script on a build.
- `measure.js` + `gapcheck.py`: prop corner minus hand corner for 4 props x every body x size x 4 views; the check passes when the new adult bodies match today's Regular body. Base build: 88 of 128 differ. This branch: 0 of 128.
- `render.js`: the comparison set (2,880 pictures: 7 cast x both bodies x sizes x props x rest/pose x 4 views, plus the plain builds). `cmp.py` compares two folders of them.
- `sheet.py`: makes `out/before_after.png`.

## Numbers (5 December)

template3.html md5: start 0739911282626ae28e897a9b3ba819d7, now 88e8c5aef71150b4bab3690420c52355. Test build compared: BUILD_ID 20261205-164018 (md5 aaba65bf...), rebuilt for the test set as 20261205-164915 (md5 7d0222ad..., differs only in the date stamp).

Comparison set, base build (bb8ce37) against this branch, auto-blink off, 2,880 pictures (base rendered twice for noise: 20 pictures, all back views, back-of-head rows):

| Group | Compared | Differ | What |
|---|---|---|---|
| Today's body, all sizes, with and without props | 984 | 0 real (13 back-of-head noise) | identical |
| New body, no prop, all sizes | 344 | 0 real (5 back-of-head noise) | identical |
| New body Regular, held prop | 264 | 132 | 3/4 and 3/4 behind only (128): prop 1 px sideways with the hand (2 px in the left hand at 3/4). Front and behind identical except the thin build (4), 1 px |
| New body Regular, keys on hip | 56 | 0 | identical |
| New body Short + Teen, held prop | 496 | 492 | prop down 7 rows into the hand (4 unchanged: prop fully hidden behind coat or body) |
| New body Short + Teen, keys on hip | 80 | 80 | down 7 rows onto the hip |
| New body Child + Small child, held prop | 464 | 464 | prop up 2 (child) or 3 (small child) rows and 1 px in: into the hand instead of under it |
| New body Child + Small child, keys on hip | 48 | 0 | identical |

Rule check (`measure.js` + `gapcheck.py`): new adult bodies, 128 placements (4 builds x 2 heights x 4 props x 4 views): base 88 differ from today's Regular body, now 0.

## Pictures (`out/`)

- `before_after.png`: Regular (Charles), Short (Frank), Teen (Timi) x mug, phone, shopping bag x at rest, posed x 3/4, front. 6x, "today | now".
- `before_after_children.png`, `before_after_hip_and_left_hand.png`: the same for children, keys on the hip, a mug in the left hand.
- `regular_closeup_one_pixel.png`: 12x pairs today | now on Regular: mug 3/4, phone 3/4, bag 3/4 (1 px left with the hand), mug front (unchanged).
- `todays_body_short_if_fixed_too.png`: today's body at Short and Teen, as it is and with the one-line change (NOT in this branch).

## Still wrong / for Chris

1. Today's body at Short height still holds props 7 rows high (kept on purpose, see above). Recommend fixing it too (one line).
2. Regular new body at 3/4 changed by 1 px (prop follows the hand). It now matches today's body exactly. Needs his eye since Regular was not expected to change.
3. Children: the prop moved up into the hand. Recommend keeping.
4. Not touched: at 3/4 a prop in the far hand is drawn over that hand on every body (layering, as today's body does).

## Progress

- [x] root cause, rule, first build (template3.html md5 at start 0739911282626ae28e897a9b3ba819d7)
- [x] comparison set base vs new, noise run
- [x] pictures
- [x] full test set: ALL PASSED (run_all.log); template3.html and test build md5 the same before and after (md5_before_tests.txt, md5_after_tests.txt)
