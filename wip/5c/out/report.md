# Stage 5c: children in the tool (report, 3 December, round 2)

**Bottom line:** Child and Small child now work in the tool on the new body, in regular and thin builds, in all four views, with generated clothes and a generated shoe in the chosen shoe colour. Round 2 puts in your four decisions and fixes the two bugs from the review. Every adult picture is unchanged: 724 of 724 test pictures match the last release pixel for pixel. Not released: waiting for your OK on the pictures.

Pictures:
- `round2.png`: before and after round 2, at 5x. It shows Darrick as Child and Small child, a saved outfit with a jacket worn on a child, 8 random child looks and the shoe.
- `children_sheet.png`: every child size and build in four views, with five outfits, at 4x.
- `shoes.png`: the child shoe in four views at 8x, beside an adult's original shoe.

## Round 2: what changed

| | What you'll see |
|---|---|
| Random child looks | On Child and Small child, a random look never picks a beard, moustache, grey or white hair, or lipstick. You can still pick them by hand. Teen and adults are unchanged, and adult random looks come out exactly the same as before. |
| Sleeves when the jacket is hidden | On a child, the sleeves now take the top's colour. Darrick as a child wears a plain white shirt, where before he had black sleeves. Going back to an adult or Teen size gives back exactly what was stored, so Darrick gets his black jacket sleeves again. This applies to every character. |
| Child shoe outline | The shoe still has its plain look. Its outline is now as dark as the outline on the original shoe drawings. I measured the drawings by program: their outline is the colour's own darkest step, the same step the tool uses for every outline. The child shoe now uses that step. In red, the child, small child and adult shoes all have exactly the same outline colour. |
| Saved outfits on a child (bug) | Wearing a saved outfit that has a jacket now hides the jacket and gives the sleeves the top's colour. The rule now runs every time the character is drawn, so no route can skip it. |
| Create: Big and Pregnant (bug) | On a child size these two tiles are greyed out and do nothing, like the toolbar buttons. |
| Presets on a child | A preset keeps its own hair and face when made a child (Darrick keeps his grey hair and lip colour), because those were picked by hand, not by a random look. |
| Unchanged | Thin + Short still lights the Teen button. Collars, turtlenecks and hoods stay off children. |

## Stage 5c as a whole (from round 1)

| | What you'll see |
|---|---|
| Size control | One row: Regular, Short, Teen, Child, Small child. Teen is the short, thin adult body. |
| New body switch | Choosing a child size turns the new body on. On a child size the button is greyed, with a note. |
| Jackets | Hidden on Child and Small child, and the jacket row in Create is greyed. A worn jacket comes back on an adult or Teen size. |
| Shoes | Children wear a simple generated shoe in the chosen shoe colour. Adults and Teen keep the original shoe drawings. |
| Clothes | Children wear generated clothes only. |

## What I checked, and how

| Check | Result |
|---|---|
| Body generator against the last release | All 8 adult entries are identical byte for byte. |
| Every cast preset and 80 random adult looks, against the last release | 724 of 724 pictures identical. That is 7 presets × today's/new body × regular/short × standing/posed × 4 views, plus 80 looks × 4 views (20 of them posed) and 2 views each on today's body. Auto-blink was off and caches were cleared before every picture. |
| Cast presets load | All 7 load. |
| Interface rules (size, switch, jacket, random looks, sleeves, outfits, Create tiles) | 37 of 37 checks pass. Highlights: 300 random child looks with no beard, grey hair or lipstick, while adults still get them; a hand-picked beard on a child stays; Darrick restores exactly through Regular and through Teen; an outfit worn on a child hides the jacket; Big and Pregnant are refused on a child. |
| Shoe outline measurement | 14 shoe drawings × 6 colours. In 77 of 84 cases the outline is the colour's own darkest step, 48 to 59% darker. The exceptions are Heels, whose edge is mostly skin, and one Slipons case. |
| Syntax check of the build | Clean. |
| Full test set (on the same build as the pictures and checks) | ALL PASSED: 30 of 30 browser sections, 0 FAIL, no crash, flags identical to the reference; code round-trip 37 true; version check 0 false; fit checks all passed; template draft check no errors. Build checksum 8cc93f19, the same before and after the run. |

## Still not right (nothing new on adults)

- **No shirt collar, turtleneck or hood on children** (as before). The collar drawings are as wide as an adult's shoulders.
- **The child shoe is plain:** one colour with its shade and outline, and no trim, laces or sole colour. From behind it looks the same as from the front.
- **Long hair and the hijab are wider than a child's shoulders** (accepted for now).
- **On the Short and Teen body:** from behind, a two-row band of hair colour shows under the nape on some hairstyles. This is the same on the last release, so this stage didn't cause it. I left it alone so adults stay identical. It's worth a fix of its own.
- The "Shed" preset named in the notes doesn't exist in the tool. There are seven presets, the same as on the last release.

## Your decisions

1. **Release 5c?** After you've seen the pictures:
   - A. Release as is (recommended).
   - B. Hold for changes.
2. **The Short/Teen nape band** (it has been there since before this stage):
   - A. Fix it as its own small job after 5c (recommended).
   - B. Leave it.
