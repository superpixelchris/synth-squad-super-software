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
- `rig2Items` (the one place that knows where the new body's hand is in this view): the held prop is moved by mapping its grip from the box of the hand that came in to the box of the hand that goes out. Same hand moved sideways = the same move. A child's own smaller hand = the same place in that hand, in proportion.
- No size, build, view or character is named anywhere in it.
- Today's body is left exactly as it was (first line of `socketSize`: `if (!rig2On()) return [0, 0]`), because the brief requires it pixel-identical. Its Short height still has the fault. Removing that one line fixes it by the same rule: a decision for Chris.

## Scripts here (run from the repository root)

- `run.sh <script.js> [build.html] [out dir]`: runs a browser script on a build.
- `measure.js` + `gapcheck.py`: prop corner minus hand corner for 4 props x every body x size x 4 views; the check passes when the new adult bodies match today's Regular body. Base build: 88 of 128 differ. This branch: 0 of 128.
- `render.js`: the comparison set (2,880 pictures: 7 cast x both bodies x sizes x props x rest/pose x 4 views, plus the plain builds). `cmp.py` compares two folders of them.
- `sheet.py`: makes `out/before_after.png`.

## Progress

- [x] root cause, rule, first build (template3.html md5 at start 0739911282626ae28e897a9b3ba819d7)
- [ ] comparison set base vs new, noise run
- [ ] pictures
- [ ] full test set
