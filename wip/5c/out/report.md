# Stage 5c: children in the tool (report, 3 December)

**Bottom line:** Child and Small child now work in the tool on the new body, in regular and thin builds, in all four views, with generated clothes and a generated shoe in the chosen shoe colour. Jackets are hidden on children and the New body switch stays on for them. Every adult picture is unchanged: 724 of 724 test pictures match the last release pixel for pixel. Not released: waiting for your OK on the pictures.

Pictures: `children_sheet.png` (every child size and build, four views, five outfits, 4x) and `shoes.png` (the child shoe in four views at 8x, beside an adult's original shoe).

## What changed

| | What you'll see |
|---|---|
| Size control | One row: Regular, Short, Teen, Child, Small child. Teen is the short, thin adult body. Big and Pregnant are greyed on child sizes. |
| New body switch | Choosing a child size turns the new body on. On a child size the button is greyed, with a note saying children are made on the new body only. |
| Jackets | Hidden on Child and Small child. The jacket row in Create is greyed with a short note. A jacket already worn comes back when you choose an adult or teen size. Teen keeps jackets. |
| Shoes | Child and Small child wear a simple generated shoe sized to their foot, in the chosen shoe colour (or the shoe drawing's own colours if it is untinted). Adults and Teen keep the original shoe drawings. |
| Clothes | Children wear generated clothes only: tops, sleeves, trousers, shorts, skirts, dresses. Cast drawings (tops, trousers) and other adult-only drawings are not worn on a child. |
| Random look | On a child size it stays a child, picks regular or thin, and never shows a jacket. |
| Fixed during review | The back of a child's head was missing (only the hair showed, with a gap above the shirt). Fixed at the cause, for every child. |

## What I checked, and how

| Check | Result |
|---|---|
| Body generator: adult entries against the last release | all 8 adult entries identical byte for byte |
| Generator checks (children, ankles, shift by 3 rows, shoulder gaps) | all pass (16 child bodies; 48 ankles; 16,776 pieces; 1,152 dressed figures, 0 gaps) |
| Every cast preset and 80 random adult looks, against the last release | 724 of 724 pictures identical (7 presets x today's/new body x regular/short x standing/posed x 4 views; 80 looks x 4 views on the new body, 20 of them posed, plus 2 views each on today's body). Auto-blink off, caches cleared before every picture. |
| Cast presets load | all 7 load |
| Size, switch and jacket rules in the interface | 23 of 23 checks pass |
| Syntax check of the build | clean |
| Full test set | ALL PASSED: 30 of 30 browser sections, 0 FAIL, no crash, flags identical to the reference; code round-trip 37 true; version check 0 false; fit checks all passed (300 random characters, every garment on every body); template draft check no errors |
| Children by eye | 14 outfits x 6 sizes/builds x 4 views (336 pictures) and 6 outfits x 5 sizes x 4 poses x 2 views (240 pictures), looked at enlarged |

## Still not right (nothing new on adults)

- **No shirt collar or turtleneck band on children.** The collar drawings are as wide as an adult's shoulders, so a child goes without until one is drawn for children (a shirt shows its V and buttons; a mock neck is plain).
- **The generated child shoe is plain.** No trim, laces or sole colour: one colour with its shade and outline. From behind it looks the same as from the front.
- **Long hair and the hijab are wider than a child's shoulders** (already accepted for now).
- **On the Short and Teen body, the same as on the last release:** from behind, a two-row band of hair colour shows under the nape on some hairstyles. Not caused by this stage; left alone so adults stay identical. Worth a fix of its own.
- The "Shed" preset named in the notes doesn't exist in the tool (seven presets, the same on the last release).

## Your decisions

1. **The child shoe's look** (see `shoes.png`).
   - A. Keep it as is (recommended for now: it follows the art rules and the chosen colour).
   - B. Add a lighter sole row, like the adult sneakers.
   - C. Draw a child shoe by hand and wear it as an original.
2. **Collars and turtlenecks on children.**
   - A. Leave them off until there's a child-sized drawing (recommended).
   - B. Make a generated child collar.
3. **Release 5c?** After you've seen the pictures: A. release as is (recommended); B. hold for changes.
