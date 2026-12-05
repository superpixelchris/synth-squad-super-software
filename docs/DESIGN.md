# Synth Squad Super Software — Design Document

2026-11-30 · Chris

## Purpose

Synth Squad is a movie, and this software is what the movie is made in. It also produces social media pieces, and later its characters, sets and scenes should be usable in a videogame.

The software has four main roles. Each should be quick and easy, with minimal tweaking needed and fine control available when wanted.
- **Characters:** create, load and save a character from scratch.
- **Sets:** create, load and save a background set.
- **Scenes:** create, load, save and animate a scene with characters and a set. Mainly dialogue driven by pre-rendered audio; also animated live from face and audio. Once a scene exists, work out the camera angles needed for full coverage and make a straightforward edit from who is speaking and reacting, following usual directing practice.
- **Export the cut scene**, either as a fully rendered video with filters for quick social upload (captions burned in and as a caption file, plus graphics on top), or as an edited DaVinci Resolve timeline with all the coverage in place for fine tuning.

Two standing requirements:
- **One animation system for everyone:** any character, whatever its size or shape, uses the same animations.
- **Everything exportable to a game engine eventually:** characters, sets and scenes.
- **Who uses it:** you, as the artist and director.
- **How it ships:** one HTML file, `Synth Squad Super Software.html`, about 15.7 MB, that runs in a browser with nothing to install.
- **Quality bar:** the work of a professional pixel artist and rigger, with no mistakes; ask before deciding anything that is genuinely your call.

## What it does today

The tool covers the whole path from one character to a rendered scene. This list is read off the current build's interface.
|  | 

Area | 

What is there
|  | 

Characters | 

Build from parts: body type (thin, regular, big, pregnant), head, hair, face, tops, sleeves, jackets, trousers, skirts, shoes, hats, glasses, jewellery, tattoos, props
|  | 

Cast | 

Named characters saved as presets: Frank, Roddy, Lauren, Darrick, Sophia, Charles, Timi. (Shed is not a character: it is an alternate costume for Roddy, Frank, Charles, Timi and Lauren; Chris, 5 December 2026.) Import and export of cast files
|  | 

Randomizer | 

One-click random look; crowds with sliders for the mix of men and women and of ages; archetypes; saved outfits
|  | 

Views | 

Four angles: 3/4 front, front, 3/4 behind, behind. Facing left mirrors the facing-right drawing
|  | 

Acting | 

Expressions, blink, talking mouths, head bob, saved poses, key-pose animations (Walk, Run, Laugh, Exclaim, Angry point, Idle, Talk, Shrug, Facepalm, Thumbs up, Point and others)
|  | 

Voice | 

Record a voice or use the microphone; the character acts the dialogue
|  | 

Scenes | 

Dialogue scenes with several characters, film styles, video render
|  | 

Art tools | 

Pixel editor, draw-your-own art for a view, template packages, sheet import, an art check and a pixel art style guide
|  | 

Export | 

Character files, four-view sheets, production export

## Fit to purpose

Roles 1 to 3 and the video half of role 4 are already built. The gaps, which you have said can wait for now, are the Resolve timeline, a caption file, social formats with graphics, and game export beyond the characters. This is read from the code on 30 November 2026; none of it has been timed for "quick and easy" yet.

### What supports the roles today
|  | 

Role | 

System | 

State
|  | 

1 Characters | 

Create page, randomizer, archetypes, saved outfits, cast library, character files | 

Built
|  | 

2 Sets | 

3D set builder: walls, rooms, floors, a prop library, lights, set cameras, depth of field; ready-made sets; set library and set packages | 

Built
|  | 

3 Dialogue from audio | 

Audio clips with lip sync; an offline speech pack (Whisper) that hears the words; "New dialogue scene" gives lip sync, acting, cameras and a first edit in one go | 

Built
|  | 

3 Live animation | 

Webcam face capture, face from a video, microphone, and Perform keys that record animations and expressions while it plays | 

Built
|  | 

3 Granular control | 

Animate page with rows for action, expression, mouth, reaction and move; key poses; motion styles; hair and cloth that sway | 

Built
|  | 

3 Coverage | 

One click blocks the characters on the set and adds a master camera plus standard coverage: wide, medium, close-ups, over-the-shoulders and reverse angles | 

Built
|  | 

3 Edit | 

Auto-cut: establishes on the wide, then shot and reverse-shot on the speakers, tightening as the scene goes on, with reactions in long speeches. Live cutting with Alt+1 to 9 | 

Built
|  | 

4 Video | 

Render page: MP4, transparent WebM or PNG frames at 1920 x 1080; film styles; subtitles burned in; several scenes at once; each camera rendered separately as well as the cut | 

Built
|  | 

One animation system | 

All bodies and heights share one skeleton and one set of animations | 

Built; checked on nine characters, not on every body and height
|  | 

Game export | 

Characters as a Spine rig (skeleton, atlas, animations, sockets), sprite sheets and frames; props as GLB and OBJ | 

Partly built

### What needs work
|  | 

Need | 

Gap | 

What already exists to build on
|  | 

Resolve timeline | 

No timeline export of any kind | 

Per-camera renders and the cut list
|  | 

Caption file | 

Subtitles can only be burned in; no caption file | 

The typed lines and their timings
|  | 

Social formats | 

The frame is fixed at 16:9, 1920 x 1080; no vertical or square reframing | 

Cameras and the render pipeline
|  | 

Graphics on top | 

No titles, lower thirds or other overlays | 

The subtitle layer
|  | 

Filters | 

Film styles exist at render; the palette filters you parked are separate | 

Film styles
|  | 

Scenes in a game engine | 

No engine-neutral export of a scene's blocking, cameras and timeline | 

The scene's tracks
|  | 

Sets in a game engine | 

Sets leave only as this tool's own package, as far as found; props do export as GLB | 

Prop export
|  | 

Characters in a game engine | 

Spine only, which needs the Spine runtime | 

Sprite sheets and frames as a fallback
|  | 

Speed of each role | 

Not measured | 

The step order Create, Moves, Scene, Animate, Render

### What does not serve the roles

These are candidates to hide or merge, not to delete, and none goes without your say.
- **Tool-making features on the main path:** the variant fixes files, the art check, the style guide, interface colours, "Older files". Decided 30 November: editing the pixel art, editing the main spritesheets and creating custom variants (a new jacket, new sleeves) stay as first-class features. The aim is to make variant fixes unnecessary: every piece drawn in its category's fixed box at an agreed anchor, so no piece needs its own position correction.
- **Several export routes that overlap:** the Export dialog (frames, sheets, GIFs, Spine, 4K), the Render page, "Export for production", the art pack, cast files and packages. Three exits would cover the purpose: video, editor timeline, game.
- **GIF export:** nothing in the purpose asks for it.
- **File size:** 15.7 MB, much of it the face tracker and other built-in data. Fine for one user; worth knowing if load time matters.

Crowds, archetypes and the Perform instruments are kept off this list: a movie needs extras, and a band needs instruments.

### Redundancy review

Read from the code on 30 November 2026. You approved the suggested changes the same day; the status column shows what was done and what was held back.
|  | 

Item | 

Why it is redundant | 

Status
|  | 

"Older files" dialog | 

Everything it imported is covered by the template package | 

Removed 30 November
|  | 

GIF export | 

Not in the purpose | 

Removed 30 November
|  | 

Cast entries in the File menu (save to cast, export and import cast file) | 

Duplicates of buttons inside the Cast library | 

Removed from the menu 30 November; the Cast library keeps them
|  | 

Separate "Screen preview (4K)" menu entry | 

Same screen as the Export dialog's 4K still | 

Removed 30 November; the Export dialog has a "Set it up" button
|  | 

Look codes and template settings on the Create page | 

Tool-building aids | 

Workshop-only since 30 November
|  | 

Four kinds of position correction, each with its own storage | 

Built-in pieces need none; new pieces are made in place | 

Waiting on Draw on body for every category
|  | 

Render page and Export dialog as two places | 

Two exits where one page could do | 

Not done: they do different jobs (scene video, character sprites); needs a design shown first
|  | 

Older view code under the newer front and back views | 

Looked like double work | 

Not redundant after all: the newer views are built from the older code's output. Untangling it is a refactor with a risk to how characters look; only as its own tested job
|  | 

Two older ways to add a custom piece from a sheet | 

Superseded by "New from this" and Draw on body | 

Already under Advanced
|  | 

Rig test, joint test sheet, parts list | 

Tool-building aids | 

Already Workshop-only

Kept on purpose: Workshop and Moves (already marked advanced), crowds, archetypes, saved outfits, the art check and auto-check, and the Perform page for music, which looks central to a film about a band.

## Art direction

The style is simple, clean pixel art with soft colour and no heavy cartoon outlines. These rules are what every change is checked against.
- **Palette:** your own "Dreamland Pop" palette is the master: 11 colour ramps plus neutrals, 64 colours. It is the swatch palette and it also drives shading.
- **Three tones:** every art piece is drawn in three greys (main, part-shade, dark) plus a highlight, then tinted. Skin and natural hair use fixed tone tables.
- **Shading follows the ramps:** a colour's shadow shifts hue the way the Dreamland ramps do (shadows cooler, lights warmer), not just darker.
- **Outlines:** the outer outline stays; lines inside the figure are softened toward the next shade. No cartoonishly dark outlines.
- **One light, top left:** whatever overhangs drops a line of shade (chin, fringe, sleeve ends, hems), and each part is shaded down its right side. When a figure faces left the light mirrors to top right, so no extra art is needed.
- **Limbs:** arms narrow a pixel at the wrist, legs a pixel each side at the ankle. Wide trouser legs and loose sleeves hang straight.
- **Backs:** a plain back gets a single crease down the spine. Shoulder-blade marks were tried and dropped because they read as a face.
- **Few sprites:** views and mirrored facings are derived from the 3/4 front drawing wherever possible. New hand-drawn art is the exception.
- **Posed limbs:** rotated pieces keep their tilted pixels. The tool runs at a higher resolution than the art, so this is accepted.

## Pixel art rules

Every change to the art or the rig is held to these rules. The only one you have agreed to break is rotation.
|  | 

Area | 

Rule | 

How the tool keeps it
|  | 

Resizing | 

Whole-number scales only, nearest pixel, never smoothed | 

Exports and the stage scale art by whole numbers
|  | 

Stretching | 

Art is never stretched or squashed to fit. A different body or height is made by adding or removing whole rows and columns at plain places, keeping outlines and details as drawn | 

Height fit, hip and thigh reshaping, the body sheets
|  | 

Pixel size | 

Every part of a figure is at the same pixel size; no mixing of big and small pixels | 

One 80 x 128 grid for every part
|  | 

Edges | 

Hard edges: a pixel is there or it is not. No soft or half-transparent pixels on the outline | 

Standing frames have none; stubble is see-through only over skin
|  | 

Lines | 

Outlines one pixel wide, no doubled corners, steps that run evenly with no jagged kinks | 

The art check; view rules remove one-row bumps
|  | 

Stray pixels | 

No lone pixels or specks; shapes are made of clear clusters | 

The tidy pass on every frame
|  | 

Colour | 

A small palette. Each material has one ramp: main, part-shade, dark, plus a highlight. Effects never invent colours; they pick from the ramp | 

Three greys plus highlight, tinted from the Dreamland ramps
|  | 

Shading | 

One light direction for the whole figure. Shadows shift hue, not just darkness. No pillow shading (dark all round the edge) and no banding (shade lines that copy the outline) | 

Top-left light pass; ramp-following shades; softened inner lines
|  | 

Shapes | 

The silhouette reads first. The same body has the same widths and heights from every angle | 

Front and back share one outline; hands and shoes one size in every view
|  | 

Dithering | 

None in this style | 

Not used
|  | 

Movement | 

At rest, parts sit on whole pixels | 

Rest layout is whole-pixel
|  | 

Rotation | 

Broken on purpose: posed limbs are rotated, so their pixels tilt | 

Accepted; the software runs at a higher resolution than the art

Decided 30 November: cameras do not need to snap to whole-number sizes. In a 3D set, characters may shrink with distance and cameras may zoom by any amount. This is the second agreed exception, alongside rotation.

## Lighting

There are two separate lighting systems, and the rim light you liked belongs to the second. This is read from the code, not re-tested by eye this session.

**1. Drawn light, on every character everywhere.** The top-left light pass described under Art direction. It is part of the character's own picture and only picks from the piece's ramp.

**2. Set light, only when a character stands in a 3D set.** Each character is a flat card standing in the room, lit by the room's lamps.
- **Lights:** up to eight per set: sun, point lamps and spot lamps, each with colour, reach and shadows. Characters cast shadows in the set and get a contact shadow on the floor.
- **Whole-figure tint:** the light arriving where the character stands tints the whole card, so someone under a red lamp is red.
- **Edge light (the rim):** only the pixels on the character's outer outline react. Each edge pixel knows which way it faces (left, right, up, down), so the side toward a lamp brightens and the side away falls into shade. Edges inside the figure, like the neck over the chest, are left alone. Strength is the set's "Edge light" slider, 0 to 250%, default 100%.
- **Shot lighting:** whoever the camera's shot is about gets a key light that lifts a dim face, and a cool rim from behind on their top and sides to separate them from the background. Close-ups get the most. Default 70%.
- **Stays pixel art:** light is worked out once per art pixel, not per screen pixel, so a lit character keeps hard pixel steps even when turned.

**Room for normal mapping: yes.** The piece that makes it possible is already there: alongside each character picture the tool sends a second hidden picture that tells the light which art pixel it is on and which way an edge pixel faces. Today that direction exists only for the outline. Normal mapping would fill in a direction for every pixel, so lamps would shade the whole form, not just its edge.
- The directions could be made automatically from each part's shape (rounding it like a cylinder or a ball), with no extra artwork.
- To stay pixel art, the result must snap to the piece's own ramp (main, part-shade, dark, highlight), never blend into new colours.
- It would need to agree with the drawn top-left light, or replace it inside sets, so a figure is not lit from two directions at once.
- Not started; recorded as a future option.

## Decisions log

These are the decisions you have made, with the reason where one was given. A decision here should not be reopened without asking you.
|  | 

Topic | 

Decision | 

Reason or note
|  | 

Palette | 

Dreamland Pop is the master palette | 

Yours; wanted professional and consistent throughout
|  | 

Shading | 

Shades follow the Dreamland ramps | 

Standard pixel-art hue shifting, applied on top of the greys
|  | 

Inner lines | 

Lighter inside the figure | 

Outlines must not look cartoonishly dark
|  | 

Light | 

Top left; mirrors to top right when facing left | 

"I don't want tons of sprites"
|  | 

Filters | 

Off the list | 

To be done far in the future
|  | 

Posed limb rotation | 

Keep as it is | 

The software's resolution is higher than the art, so soft edges are not an issue
|  | 

Hair | 

Leave hair alone; only stray pixels removed | 

Hair wisps off the outline are acceptable
|  | 

Head and hair outline | 

The back view matches the front's outline | 

Front and back must be the same person
|  | 

Ears from behind | 

Tucked in | 

|  | 

Pregnant body | 

Regular frame plus belly | 

|  | 

Bare arms | 

Moved in by 1 pixel only | 

|  | 

Big body arms | 

Brought in 2 pixels each side | 

"Yes this looks better"
|  | 

Arms from behind | 

Never held behind the back | 

|  | 

Front view width | 

Chest as wide from the front as at 3/4 | 

You noticed the front looked thinner
|  | 

Randomizer | 

A single random look ignores the sliders: 45% men, 45% women, 10% in between, even ages, about 20% get one twist. Sliders steer crowds only | 

|  | 

Contact shadow, blink, bob | 

Already exist | 

Not to be rebuilt
|  | 

Compatibility | 

Old files need not load, except cast presets, which must | 

|  | 

Stubble | 

Stubble stays see-through over skin; the few soft pixels hanging past the jaw are removed | 

Left to Claude's call; a before and after was shown

## How characters are built

A character is a stack of separate parts laid out at rest, tidied by rules, turned to the wanted view, then posed. Each drawn frame goes through these steps in order.
- **Parts placed.** Every worn part is tinted from its grey art and put at its rest position. Arms, legs, hands and shoes are pairs, one mirrored from the other.
- **Body fitted.** Height, body type and one-sided moves are applied; arms and legs shift in or out for thin and big bodies.
- **Fit rules.** Rules make the parts meet cleanly: sleeves over arms, collars over necks, tops under jackets, waist joins, knee joins, shoulder joins.
- **View built.** The 3/4 front is the drawn view. The front is made from it; the back is the front's body seen from behind; 3/4 behind is the back turned.
- **Limbs tapered.** Wrists and ankles narrow; from the front a pixel of each arm tucks behind the body.
- **Tidy and light.** Stray specks are removed, inner lines softened, the top-left light and the spine crease added.
- **Posed.** Parts are rotated on the skeleton for poses and animations, then drawn.

Rules that keep the views consistent:
- Front and back share one body outline, head and hair outline included.
- Hands and shoes are the same size in every view; shoes are drawn by kind (dress, sneaker, boot, flat, heel).
- Every result is cached by what went into it. A cache keyed on the wrong thing shows up as art landing on the wrong part, which is what caused the hair-on-hand bug.

For whoever works on the code: the source is `template3.html`; `cleanup/rebuild.sh` builds a test copy and `release.py` produces the delivered file. Settings live in `DEFAULT_SETTINGS` with numbered migrations.

## Rig standard and plan

The goal, agreed 30 November 2026: high-quality rigs with consistent art in all four views, from the least artwork and the least hand tweaking. The character is a paper doll with pins at the joints; the pins belong to the doll, never to the clothes.

### Foundation first, no patches

Decided 30 November 2026, and it overrides the build order below where they conflict: problems are fixed where they start, in the art and how it is designed for the rig, never by a repair step added later in the drawing. Simple and correct at the bottom, so that fine control higher up is cheap.

The root cause of most faults found so far is one thing: the art was drawn as costume pieces for a single 3/4 picture, and everything else (other views, other bodies, joins between parts) is worked out from it afterwards by rules. Each rule leaves small errors, and repairs were then stacked on top.

The foundation that removes the cause:
- **The body is the single source of truth.** One mannequin per view and per body type, drawn by hand, with its joints. Its outline is the outline of everything worn close to it.
- **Clothes are made from the body, not beside it.** A garment is the body's own shape for the region it covers, grown by its thickness, plus pieces painted on it. Tops already work this way. Because a garment comes from the same shape as the body under it, it cannot gap, poke through or disagree between views.
- **Parts overlap at the joints by design.** Each limb part ends in a rounded cap that sits inside its neighbour, so bending never opens a gap and no join rule is needed.
- **Four views by drawing the body four times, not by bending one drawing.** That is a small amount of art, about ten body parts per view. Clothes then follow in every view for free. Heads, hair and hats are the exception: one drawing each, turned by rule, with a hand-drawn view only where wanted.
- **Shading comes from the body's form and one light**, worked out in one place, not painted into each piece. The same information is what normal mapping would need later.

Repairs now in the tool that this foundation should make unnecessary, to be removed as each area is rebuilt:
|  | 

Repair | 

What it covers up
|  | 

The tidy pass on every frame (specks recoloured or removed) | 

Parts that do not quite meet. Measured on 100 characters: 59 pixels changed at 3/4, 211 from the front, 56 at 3/4 behind, 130 from behind
|  | 

Skin slivers beside a narrow jacket recoloured from behind | 

The jacket and the body under it being different widths
|  | 

Front arms tucked a pixel behind the body | 

The front view being built from the 3/4 view, not drawn
|  | 

Limb taper applied after layout | 

Limbs drawn as straight tubes
|  | 

Stubble pixels trimmed past the jaw | 

A beard drawn wider than the face it sits on
|  | 

About twenty fit rules (sleeve fit, collar fit, waist join, knee join, shoulder join and others) | 

Separate pieces being fitted to each other after the fact
|  | 

One-side moves on 47 shoe and calf entries | 

Feet placed by hand per shoe

Not repairs, and staying: the top-left light and the softer inner lines, which are style.

### The body as it stands (mannequin review, 30 November 2026)

The body was laid out bare in four views and four body types. It is not yet a complete mannequin; these are the gaps the foundation work starts from.
|  | 

Finding | 

Detail
|  | 

No lower body of its own | 

There is no pelvis, no bare leg and no foot. With nothing worn below the waist, nothing is drawn. Bare legs only exist as part of the trouser art, and feet only as shoes
|  | 

The 3/4 body is the front body | 

Shoulders 30, chest 34, waist 34 pixels in every view. Only the head, the legs' layering and the shoes turn; the torso is 25 wide at 3/4 against 26 from the front
|  | 

The torso is a box | 

No waist or hip shape on any body type. Thin, big and pregnant differ in width only: torso 22 to 24, 26 to 30, and 26 to 32 wide
|  | 

Pregnant | 

The belly shows as a small bump at 3/4, not at all from the front, and as a rounded lower edge from behind
|  | 

Thin | 

Darker strips show down the sides of the torso where the arms overlap it
|  | 

Proportions | 

102 pixels tall with the head 27 of them: under four heads tall, with short legs. This is the style, noted so it is kept on purpose

The cast originals were kept before any rebuild: the seven built-in characters (Roddy, Charles, Frank, Timi, Lauren, Darrick, Sophia) as character files, pictures in four views, and the whole tool as it was on 30 November. Their original art pieces also stay on the sheets as their own variants; rebuilt versions are added beside them, not over them.

Mannequin decisions, 30 November 2026: the 3/4 body is properly turned; a slight waist is fine; the mannequin gets its own bare legs and bare feet. A first proposal for the regular body was drawn as a picture outside the tool, made from today's own body art so the style is kept: one continuous body with a pelvis, bare legs and feet; at 3/4 the torso is 3 pixels narrower on the far side with the far arm and leg tucked behind. Awaiting your approval before the other body types are drawn or anything is built on it.

Two standing rules added the same day:
- **T-pose first.** Every character is considered, drawn and rigged in a T-pose: arms straight out to the sides. Arms hanging at the sides hide the torso's sides, the armpits and the shoulder joins, so anything designed that way only works in that one pose.
- **The mannequin stands alone.** It must exist as a complete naked body by itself, not as something that only looks right once clothes are on it.

The second proposal follows both: the regular body in a T-pose in four views, as a picture outside the tool. The arm is one drawing turned out from the shoulder joint by a quarter turn, which moves pixels without tilting them, and mirrored for the other arm. At 3/4 the arms are shortened by taking out whole plain rows, never by squashing. Awaiting your approval.

The five rules:
- **One skeleton for everyone.** Any size or shape uses the same joints and animations.
- **Draw on the body, not in a box.** A piece is painted on the character and cut onto the limbs by the tool. Nothing is lined up by hand.
- **One drawing per piece.** The 3/4 front is drawn; front, back and 3/4 back are built by rules. Another view is drawn only as an exception.
- **One drawing fits every body.** Draw for the regular body; other bodies are fitted by rule. Existing hand-drawn body versions are kept.
- **The tool checks, not you.** A new or changed piece is tried in every view, body and key pose, and problems are listed.

The build order:
|  | 

Step | 

What | 

Status
|  | 

1 | 

Position corrections folded into the artwork | 

Already true: checked 30 November. Every built-in piece sits at its exact place in its box and carries no correction. Two leftovers remain: a calf rule in code and 47 left or right moves, mostly shoes
|  | 

2 | 

Draw on body for every category, with the joints shown as guides | 

Changed direction 30 November: pieces painted in the tool, with holes, cover tops, sleeves and trousers (see Pieces below). Jackets and skirts still to do
|  | 

3 | 

Make a new piece from an existing one and paint it in place | 

First part built: the "New from this" button. A live four-view preview and a body switcher while painting are not started
|  | 

4 | 

Automatic check on save, with a plain list of anything to look at | 

Already exists for pixel edits; to be extended to new pieces
|  | 

5 | 

A list of exceptions: pieces with their own hand-drawn view or body version | 

Not started
|  | 

6 | 

Retire variant fixes and the related import files | 

Not started

How "New from this" works: it copies the piece a part is showing into a spare place on the same sheet, in the same position, wears it and opens it for painting. The copy behaves exactly like its source (how it is drawn from other angles, what covers what, its left and right moves, a hairstyle's back hair) and only its name is its own. Tested on 234 pieces in 14 categories: every copy matched its source in all four views, with the eye rows left out of the comparison because of blinking. It does not work for tops and trousers, which are built from pieces and styles; those use Draw on body.

A note for whoever builds a release from a template package: the package now carries `likes`, which records which piece each copy was made from. The build must keep that link, or a copy will stop behaving like its source.

Also already in the tool: a button that makes thin, big and pregnant versions of a regular drawing by adding or removing plain columns, which is rule 4 in practice.

### Pieces: paint and holes

Decided 30 November 2026: custom clothing detail is made as pieces laid on a garment, the way pockets work. A piece either adds paint in the garment's shades or cuts a hole that shows what is underneath.

This was already how tops are built. A top is a plain torso plus pieces, each drawn in place on the body: collars, buttons, pockets, prints and patterns, shapes, and layers worn over it. The tool ships 20 of them. Trousers and sleeves take pieces too (waist, pockets, detail, hem; cuff, print). Each kind has its own rule for where it sits on every body, and front-only kinds (pockets, buttons, prints) are left off the back.

What a piece can contain:
|  | 

Ink | 

What it does
|  | 

Light, main and dark shade | 

Take the garment's colour, so the piece recolours with it
|  | 

Its own colour | 

Stays as painted whatever colour the garment is
|  | 

Hole | 

Cuts the garment away; skin, or whatever is worn under it, shows

Built 30 November: "Paint it here" in the "Your own clothing piece" window. You paint on a faint guide of the garment with those inks, the character wears the piece as you paint, and it is shown from all four sides with buttons to try it on each body. Your pieces can be reopened and changed. Before this, a piece had to be drawn in another program on a downloaded template.

Fixed along the way: a hole in a pocket piece was ignored; a hole in an open top was filled by the undershirt; and a changed piece kept showing its old drawing.

Known limits:
- A hole of one or two pixels is treated as a stray speck by the tidy pass and filled in. Holes need three pixels or more.
- Pieces cover tops, sleeves and trousers. Jackets and skirts cannot take pieces yet.
- Pocket, button and print pieces do not show from behind, by design.

Where things stand before step 1: every category already has one fixed box size (hips has two), joints already belong to the skeleton, and "Draw on body" exists for tops, trousers and shoes. The 9 piece corrections on file are applied when the sheets are built, so the delivered tool carries none.

## Working agreement

Changes are made to a professional standard, tested in proportion to their size, and delivered as a new copy of the file each time.
- **Ask first** when a decision is genuinely yours: a look, a trade-off, anything that could reasonably go either way.
- **Rundown before big changes.** Anything that alters the outline or look of every character gets a preview or a before and after.
- **Small fixes** get a quick check. **Character changes** get the full test set: the 30-section suite, the fit check on 300 random characters, the code round-trip, the version check and the template draft check.
- **No silent regressions.** If a change breaks something that worked, it is said plainly in the next report.
- **Toggles for style changes.** New looks get a switch under Advanced, Shading where practical (shade colour shift, light, softer inner lines, tapered limbs).
- **Delivery:** each release is sent as `Synth Squad Super Software.html` with a short note of what changed.

## Audit record

A full audit of the art, the rig and the polish was requested as the last step. The first pass checked 128 characters in four views and nine characters through twelve animations.
|  | 

Finding | 

Status
|  | 

Hair drawn over a hand when turning from 3/4 behind to behind | 

Fixed
|  | 

Trouser legs from behind wider than from the front | 

Fixed
|  | 

Skin or scarf slivers between a narrow jacket and its sleeves | 

Fixed
|  | 

Animations: no detached parts in any frame | 

Clean
|  | 

Art sheets: only the fixed grey codes, no stray colours | 

Clean
|  | 

Soft edges on rotated limbs | 

Accepted: resolution is higher in the software
|  | 

Soft stubble pixels past the jaw on Frank and Roddy | 

Fixed
|  | 

Hair wisps off the outline | 

Accepted

## Open items and parked work

Nothing here blocks use of the tool. The first group you asked to revisit later; the second is known and small.

Parked by you:
- Roddy's 1 to 3 stray pink collar pixels on the shoulder.
- Two of 47 shoe pairs sit a pixel off-centre from behind.
- Drawn back art for the busty tops and the cast tees (today their backs are built from the front art).
- The pregnant belly does not show from the front or from behind.
- Filters over the palette.

Known and small:
- Hair tops sit a pixel lower from the front on a few styles.
- A few tops are a pixel lopsided under sleeves.
- Sophia's nape shows a window of skin from behind.
- Jacket far lapels have ragged edges at 3/4.
- Head shapes are nearly identical once hair is on.
- Cast heads sit at different heights by design: Lauren and Darrick 2 pixels lower, Sophia 1, and Frank's front head is 2 pixels taller.
- From 3/4 behind, the spine crease sits at the visual middle of the back, not shifted toward the far side.
- Jackets and coats are still 1 to 2 pixels narrower across the chest from the front than at 3/4.

## Questions for you

The purpose is now written down. These remaining answers decide the order of the work.
- At what size are the characters finally shown in the movie, and is 1920 x 1080 the delivery size?
- Which social formats matter: vertical 9:16, square, or both?
- Which game engine is most likely? It decides the export format.
- Which version of DaVinci Resolve, and is the free version enough?
- Are there parts of the tool you never use that could be hidden?
- What is slow or annoying today in each of the four roles?

## Mannequin progress (30 Nov 2026)

Pictures only so far; nothing below is in the tool yet. Files: `/home/claude/rig/mannequin/` (`mann5.py` draws the body, `tee.py` the tee, `raw_<body>/` holds the tool's untouched body art, `out/` the results).
- **One generator, four bodies, four views.** Regular, thin, big and pregnant are drawn in a T-pose by one renderer: outline on the outer edge, a soft line only where one part passes in front of another, one shade rule for the top-left light.
- **Built from raw art.** Earlier mannequin pictures were exported with the limb taper and tidy/light passes baked in, so bare arms and legs were tapered twice. The mannequin now starts from the untouched art. The released tool still has this: its limb taper thins bare legs and arms that already taper. To be removed when the body goes into the tool, not patched.
- **Heads.** Front head redrawn 24 wide, symmetric, complete outline. Behind = the same outline with nothing inside but the skull-base line (no inner ear pixels). 3/4 behind = mirror image of the 3/4 front head, outline only.
- **3/4 rule.** The turned body sits 2 px toward the facing side so the neck lands under the 3/4 head; the 3/4 behind silhouette is the exact mirror of 3/4 front with near and far parts swapped.
- **Plain tee proof.** The tee is the body's own shape let out by 1 px, the arm's own shape for the sleeve, a drape rule (below the armpit cloth never tucks back in under something wider above), V neck in front and straight behind. It fits all four bodies in all four views with no position numbers, no per-body corrections and no tidy pass.
- **Open observations.** Thin body's legs are the regular legs moved inward (calves touch all the way down). Pregnant front widens on both sides; its 3/4 also bulges slightly at the back (raw art). Cloth shading is minimal in the proof (line, armhole seam, light rule) compared with today's tee, which has a drawn lower shade band, pocket and back crease.
- **Next.** Decide the shading level for body-made clothes, then sleeves/lengths, trousers, jackets, skirts, removing each repair as it becomes unnecessary; then move the body and the garment builder into the tool.

### Garment builder (30 Nov 2026, later)

`/home/claude/rig/mannequin/garments.py` replaces `tee.py`. Still pictures only.
- **One cloth renderer** for every garment: line on the garment's outer edge, a seam where one piece lies on another, shade away from the top-left light, plus one computed shade band.
- **Top:** sleeve length is a fraction of the arm, shoulder to wrist (none, cap, short, elbow, long); hem is a row (crop, waist, hip, long); neck is V or crew in front, straight behind. Hang rule below the armpit.
- **Trousers:** seat and legs are the body's shape let out by 1 px on the outside only (the gap between the legs is kept); length is a row (shorts, knee, full); the near leg carries the inner seam; one waistband line.
- **Defaults taken** (user said move forward without answering): one computed shade band on tops; thin legs and pregnant shape left as the existing art.
- **Checked:** short tee + full trousers on all four bodies in all four views, and six length combinations on regular, with no per-body or per-view numbers.
- **Next:** skirts and jackets the same way, then move the body and builder into the tool beside today's system.

**User answers (30 Nov):** (1) cloth shade band approved, wanted curved like the originals: the band's top edge now curves up toward both sides, further on the side away from the light. (2) Thin legs stay as they are. (3) Pregnant front and behind had sharp angles: the belly is now a rounded swell that turns under in even one-pixel steps, with an under-belly line and shade in front and flank shade behind. This also covers the parked item "pregnant belly not visible front/back" for the bare body.

**Skirts and jackets (30 Nov):** added to `garments.py`, pictures only. Skirt = one piece, the seat let out 1 px, hanging over both legs, widening 1 px each side every few rows below the hips; lengths mini, knee, long; waistband line and curved shade band. Jacket = the top builder with the body let out 2 px, hem 3 rows lower, long sleeves, worn open (a deep V running down as a 2 px gap, a lapel line beside it; behind, a collar line). Checked on all four bodies in all four views. Open before moving into the tool: whether the tool takes the new 24-wide front head (every front hair, hat, glasses and beard piece was fitted to the 23-wide one) and whether hands stay as the tool's drawn hands.

### Moving into the tool: decisions and rig proof (30 Nov)

**User decisions:** keep the existing 23-wide front head in the tool (only fill its missing outline pixels); keep the tool's drawn hands (the mitt is only the mannequin's stand-in); the new body and body-made clothes arrive beside today's system as a per-character switch, cast untouched until each is recreated and approved.

**Rig proof** (`mannequin/rig.py`, pictures only): the mannequin is cut into the parts the tool poses (upper arm, forearm, hand, thigh, calf, pelvis, torso, neck, head; arm halves overlap rows 61 to 65, leg halves rows 95 to 99, same as the tool). The figure is drawn once at rest as a whole, then split back into parts; hidden overlap is filled so nothing opens when a joint bends. Checked: the parts put back together at rest equal the whole drawing exactly, front and 3/4.
- **A, parts turned (what the tool does today):** works, but a raised arm keeps the soft line it had where it lay against the body, and its shade turns with it.
- **B, line and shade redrawn after posing:** clean outline and correct light in every pose. In the tool this means drawing the posed character at pixel size first and enlarging after, so turned limbs would be whole pixels; it is a renderer change whose effect on the lighting pipeline is not yet checked.
- **Plan:** go in with A (same behaviour as today, same part data), keep B as a later upgrade.

**Hook found in the tool:** `template3.html` around line 4465, after the view is laid out and before `limbTaper` and `despeckle`; a switched character would take its body and clothes from the new builder there and skip both passes.

### New body in the tool, stage 1 (released 30 Nov)

**User decision:** parts turned (not line redrawn after posing); the scene lighting does the bulk of edge relighting.

**What is in the build:** Advanced ▸ Shading ▸ "New body (in progress)", saved with the character as `rig2`. Switched on, the character's bare body comes from the body pack in all four views and all four body types, in the character's own skin tones, posed by the existing rig. Clothes and shoes are hidden for such a character until the garment builder is ported; hair, face and hands are today's. Today's body and the cast are untouched (full test set passed: 30 sections, same flags, 37, 0, fit passed, template OK).

**How it works:**
- `mannequin/pack.py` writes `body_pack.json`: per body and view, each part as an index picture (0 clear, 1 main, 2 shade, 3 line, 4 soft line) in the tool's item coordinates, the layer order, and joint offsets. It is embedded in `template3.html` as `RIG2_PACK`. To change the body: edit `mann5.py`, run `pack.py`, paste the JSON, rebuild.
- `rig2Items` (before `limbTaper`) swaps the pictures of torso, hips, neck, upper arms, forearms, thighs and calves, hides clothes, moves the hands with their arms, adds any part the outfit left out, and applies the pack's layer order. Skin tones are read off the character's own drawn skin.
- No taper and no tidy pass run on the new body; `rig2Tidy` runs today's line and light pass only on what is not the new body (head, hair, hands).
- At 3/4 the body sits under the turned head (near side +2, far arm -1); `jointRest` adds the same offsets so limbs turn on their own joints.
- 3/4 behind is drawn mirrored by the tool, so its pack parts are stored the other way round. From behind the tool merges each trouser leg into one piece; the new body always gives thigh and shin, so the knee bends from behind too.

**Not done yet:** clothes on the new body (port `garments.py`: top, sleeves, trousers, skirt, jacket, mapped from what the character wears); bare feet as their own part so the foot bone works, and shoes; the head fixes (front outline pixels on the 23-wide head, behind ears, 3/4 behind head); recreating the cast.

### New body, stage 2a: top and trousers (released 30 Nov)

A switched character now wears a top and trousers made from the body. Full test set passed; today's body and cast untouched.
- **Made at rest, baked into the pack.** `mannequin/wear.py` builds each garment on the body at rest (arms down), draws it whole once and splits it into the pieces the rig poses: top body, upper and lower sleeve, trouser seat, thigh, shin. `pack.py` adds them to `body_pack.json` as `top:<none|short|long>:<piece>` and `trs:<shorts|knee|full>:<piece>`, indices 1 main, 2 shade, 3 line. The pack also carries one layer order for the dressed figure (each sleeve just above its own arm; from behind, arms and sleeves under the body).
- **In the tool** (`rig2Items`): what the character wears is read before its old clothes are set aside. Top = a visible top; sleeve length from the sleeve's `smod.len` (none, short, else long) or from which sleeve pieces are drawn. Trousers = a drawn hips piece; length from `hips.tmod.len` (shorts; full; 3/4 and knee both map to knee). Colours come from `shadesOf` of the top and hips slot colours.
- **Fixed for now:** hem at the hip, V neck, regular fit. **Not yet:** skirt, jacket, shoes and feet, crew neck and other hems, wide fit, pockets/collars/prints/painted pieces, patterned or multi-colour clothes.
- **Seen on the cast:** all seven draw with their own colours and lengths; Sophia (skirt) shows bare legs and jacket wearers lose the jacket until those are ported.

### New body, stage 2b: skirts, jackets, sizes (released 30 Nov)

Full test set passed; today's body and cast untouched.
- **Skirt:** one piece on the skirt slot (root bone, as today), lengths mini, knee, long. **Jacket:** body piece only on the jacket slot (torso bone, as today; its sleeves are the character's own sleeve slots), let out 2 px, open in front, lengths hip, thigh, long. For both, the length is the one whose hem is nearest to where the worn piece ends. Pack keys `skt:<len>:skirt`, `jkt:<len>:jacket`. Every garment piece takes its own slot's colour.
- **Sizes (user asked for a system for small characters).** Rule: every size is its own drawn body in the pack; nothing is resized. The tool's short height is the first: `pack.py` removes the tool's ten short-height rows from the body and garment shapes first, then draws line and shade, so there are no broken lines. Pack keys `<body>|short`. Clothes follow automatically because they are made from the body. A new size (a child, a very small character) = a new mannequin body with its own proportions and joints; open question to the user what sizes are wanted.
- **Pack size** is now about 660 KB (4 bodies x 2 heights x 4 views, body and all garment variants).
- **Still to do on the new body:** feet as their own part and shoes; hems and necks other than hip and V; wide fit; details as pieces; patterned clothes; head fixes; then recreate the cast.

### New body, stage 2c: feet and shoes (released 30 Nov)

Full test set passed; today's body and cast untouched.
- **Feet:** the leg is now thigh, shin (rows 95 to 113) and foot (rows 110 down); the bare foot rides on the shoe slot, so it turns on the foot's own joint.
- **Shoes:** the foot let out by 1 px and up over the ankle, sole on the ground line with a shade line above it; under the trouser hem. Pack key `sho:on:shoe<side>`. Shoes are drawn in their own colours in the tool (tint none), so their three tones are read off the worn shoe (`rig2Sample`).
- **User, on sizes:** Frank and Timi were designed as short characters, and children will come later, so a small rig is needed. Short height is in; a child body is still to draw (own proportions and joints) after the remaining clothing work.

### New body, stage 3a: details as overlay pieces (released 30 Nov)

Full test set passed; today's body and cast untouched.
- **Rule:** a detail is a small overlay on one garment piece that only re-tones pixels the piece already has (2 shade, 3 line). Details mix freely because each is its own overlay; no combination is drawn in advance. Pack key `<garment key>+<detail>`, e.g. `trs:full:calvesL+turnup`. In the tool the overlay is an extra item on the same slot and joint, directly above its piece.
- **Built:** sleeve ends cuff, rib, roll, shirt, buttons (from the sleeve's `smod.end`); sleeve lengths now none, short, elbow, 3/4, long (same names as the tool); trousers belt, jeans pockets (diagonal in front, patch pockets behind), cargo pockets, turn-up, jogger cuff, pinstripe, plaid (from `hips.tmod` waist, pocket, detail, hem). `wear.sleeve_ends`, `wear.trouser_details`.
- **Not built:** ripped (needs a hole overlay), trouser fits (slim, wide, suit), top necks/hems/fits, top details (collar, buttons, pocket, prints: the cast's tops are named pieces, not structured options, so they need a mapping), painted user pieces, patterned clothes, jacket types (waistcoat, suit, long coat differ only by length so far).
- **Correction:** Timi's preset is short height and draws short on the new body; an earlier note of mine said otherwise.
- **Sizes:** pack is now about 1.1 MB; pinstripe and plaid overlays are the largest part. If size matters later, patterns can be computed in the tool instead of stored.

### New body, stages 3b to 3e (released 30 Nov, evening)

**User instruction:** move through all remaining stages without stopping to ask; hold each stage as a rollback; review at the end. Rollback points are in `/home/claude/rig/stages/` (see its README): 3a details, 3b fits, 3c top details, 3d heads, 3e accessories. Each release passed the full test set (30 sections, same flags, 37, 0, fit passed, template OK); today's body and the cast are untouched.
- **3b fits.** Top body is drawn by itself, keyed by hem (crop, waist, hip, long) and neck (crew, v, deep); sleeves keyed by length and hem. Hem = the one nearest to where the worn top ends. Neck is read off the worn top's drawing in front views (`rig2Neck`). Trousers keyed by length and fit: slim (the leg's own shape), classic (let out 1 px), wide (hangs straight from the hip); suit = classic plus a crease overlay. Pinstripe and plaid are now computed in the tool (`rig2Img` pattern), not stored.
- **3c top details and jacket types.** From the worn piece's name: a shirt gets collar and button front and a V neck; "Pocket" a chest pocket; knit, pullover, hoodie a ribbed hem. Jackets: open (lapel line), waistcoat/vest/denim (V to the chest then a buttoned closing line), zip/overalls (closed to a round neck, one line).
- **3d heads.** For the new body, skin on the figure's outer edge is line on the head and ears (`rig2Outline`), which fills the missing front outline pixels on the 23-wide head; from behind, ears carry no inner line. The 3/4 collar-back rule is off for the new body. **Not fixed:** the 3/4 behind head is still today's narrow shape (it now has a full outline).
- **3e accessories.** Ties, scarves, lanyards, badges, capes, mantles, hoods and tattoos are kept as today's drawn pieces on the new body. A skirt is straight or flared according to the worn one (`rig2Flare`).
- **Bug found and fixed on the way:** an edit dropped a variable and the new body silently fell back to today's art; caught by the cast sheet before testing. If the new body ever fails it falls back to today's drawing rather than breaking.

**What still differs from the original cast** (see `cast_old_vs_new_body.png`): shoes are one plain shape (no heels or boots); suits have no pocket flaps or cuff detail; Roddy's top shows below his jacket; Lauren's overalls draw as a plain top with no straps; prints and painted pieces are not carried; ripped trousers not built; modular tops (`tmod`) not mapped; 3/4 behind head shape; child body not drawn. Pack is about 2 MB of the 17.7 MB tool.

### Review feedback, 30 Nov late: line and shade, legs, old styles

**User:** the new clothes are only OK as basic recreations; outline and shading too dark against the main colour. Shown three options; user said the lighter shading works better. **Option A is now the default** for the new body's clothes: shade about 20% darker than main, outer line about 35% darker, lines inside the figure (cloth meeting skin or other cloth: hems, cuffs, openings) in the old shade tone. `rig2Tone`, setting `rig2Tone` (0 full ramp, 1 option A, 2 softer). The pack marks inner lines as index 4 (`wear.INSIDE`). Measured before: skin shade 3% and line 15% darker than main; clothes 37% and 59%.

**User:** legs looked lopsided from behind. Cause found: a shade column was drawn beside every inner line, so the centre line between the legs was two pixels and both sat on one leg; and the two shoes were let out on the inside and closed into one mass. Fixed: shade sits beside the outer line only (body and clothes), shoes are let out on the outside only. Stage `3f_legs_tone`.

**Bent legs, as seen:** knees bend in all four views; a bent wide trouser leg shows a hard corner at the knee; a lifted thigh shows the seat's lower corner; a skirt does not follow the legs (it rides the root, as today's does). These come with parts turned.

**Old styles to replicate (inventory from the tool):** tops 32 named, of which most have a structured recipe in `MODT.presets` (base + collar, buttons, pocket, print, pattern, hem, shape, layer); modular top pieces: collars 7 (crew, V trim, scoop, turtle, open collar, hood with strings, square), buttons 3 (placket, henley, plain placket), pockets 4 (chest, patch, work, pouch), print 1, pattern 1 (cable knit), hem 1 (ribbed), shape 1 (tank), layers 2 (pinafore, shirt and tie). Sleeves: 13 upper, 14 lower (fits full, fitted, suit, coat, baggy; ends cuffed, ribbed, rolled, striped). Trousers 18 (classic, belted, ripped, slim, plaid, regular, joggers, cargo, wide, suit, pinstripe, chinos, plus cast ones). Jackets 14, skirts 4, shoes 16 (brogues, loafers, oxfords, sneakers, skate, hightops, slip-ons, heels, boots, tall, flats, plus cast ones), neckwear 15 (kept as drawn), hood 1, and a female torso / busty top set that the new body has no shape for yet.

**Proposed way to replicate:** a style catalogue (one table, every old option with its new recipe), read from the structured options rather than names or pixels. Three kinds of recipe: shape (changes the silhouette, made from the body), overlay (re-tones existing pixels), add-on (adds pixels beyond the garment: turtle neck, standing collar, hood, heel). Add-ons are not built yet. Acceptance by side-by-side sheets per category. Open questions put to the user: exact copy or same options redrawn; order of categories; bust as a body type or a feature.

### Decisions and the joint standard (30 Nov, night)

**User decisions on replicating old styles:** (1) very close to the originals, but err on the side of simple; (2) order: tops and collars, then shoes, then jackets, then sleeve fits; (3) bust is simply breasts: a feature, with shadows of the breasts and cleavage where appropriate (not a separate body type).

**User on joints:** legs and arms are to be designed so joints are not square; think as a professional rigger and pixel artist about how they move (rounded tops on lower limbs or rounded bottoms on upper limbs).

**The joint standard (proposed, built, stage ****`3g_round_joints`****; ****`rig.joint`****):**
- A joint is a disc centred on the pivot, as wide as the limb there. Both halves own the whole disc.
- The lower half lies on top (forearm over upper arm, shin over thigh, foot over shin). The upper half's round end carries its line, hidden at rest; the lower half's round start has none.
- A disc turned about its own centre does not move, so the halves stay sealed at any angle. Bent, the outside of the joint is the upper half's round end coming into view; the inside is the lower half's edge crossing the upper, a crease.
- The pivot must sit on the limb's centre line. The tool's leg pivots did not (left leg 2 px off, right 0), so for the new body the joints are moved onto the centre line (pack `jx` per limb, added in `jointRest`); `dx` stays as the body shift that hands follow.
- Clothes follow the same standard: a sleeve or trouser leg is made as one tube and cut at the same pivot (`wear.top`, `wear.trousers`).
- The pelvis's lower corners follow the hip discs so a lifted thigh shows no square corner.

**Seen in the tool:** elbows and knees bend round and clean, bare and dressed, front and 3/4 (`joints_square_vs_round.png`). Not yet designed: shoulder and hip as proper ball joints, wrist, the skirt following the legs, and what a deep bend should do to cloth (folds).

### Pivot standard (30 Nov, night; stage `3h_pivots`)

**User:** move forward with the other joints; make sure pivots follow rigging best practice and that it is recorded so it is done correctly.

**Audit result:** before this, only elbow, knee and ankle x had been centred, and a per-limb offset wrongly moved the left ankle 2 px (never released). The tool's own skeleton is one set of pivots for all views, made for the 3/4 art: its leg pivots were 6.5 px left and 4.5 px right of the body's centre, and its ankles sat 2 px and 1 px off their knees.

**The record is ****`/home/claude/rig/mannequin/PIVOTS.md`** (rules, the table of every pivot against the tool's, and what is not yet designed). The numbers are produced by `rig.py` and stored in the pack as `jx` per bone, `[dx, dy]`; `jointRest` adds them for the new body only. Never hand-edit them.

**Rules in short:** a joint is a disc on the pivot, lower half on top; pivots sit on the limb's centre line and a limb is a straight chain at rest; left and right mirror about x = 40 in front and behind; shoulder is a ball of radius 3.5 whose top is the top of the arm (pivot y 48.5, was 47); elbow and knee halfway along (upper arm 13.5, forearm 14, thigh 15, shin 14); hip is a ball on the leg's centre line at y 82 inside the pelvis; ankle on the shin's centre line where shin meets foot; wrist on the arm's centre line with the drawn hand moved to it; head pivots inside the jaw at the drawn head's centre; a limb should keep its width parity (known exception: forearm 7 to 6).

**Seen in the tool** (`all_joints_posed.png`): rest, arms out, T-pose, arms overhead, leg lift with feet flexed, legs apart, tilt; bare and dressed, front and 3/4. Shoulders and hips stay round, nothing opens.

**Not yet designed:** wrist as a disc, toe bones, skirt following the legs, cloth folds at deep bends, child body.

### Tops and collars from the tool's recipes (released 30 Nov, stage `3i_tops`)

Stages `3h_pivots` (round joints, pivot standard) and `3i_tops` are released; each passed the full test set.

**How a worn top is read now:** its recipe is `MODT.presets[top.a]` merged with the slot's own `mod` (collar, buttons, pocket, detail, shape, layer). Tops with no recipe (cast tees, busty tops) fall back to the name and to reading the neck off the drawing.

**Three kinds of recipe, all now built:**
- **Shape:** one high-necked body per hem (crop, waist, hip, long). Pack key `top:<hem>:top`.
- **Hole:** neck openings and the tank cut are cut out of that body in the tool (`rig2Img` cuts; what is left beside a hole becomes an inner line). Pack keys `cut:crew`, `cut:v`, `cut:deep`, `cut:square`, `cut:tank`. This replaced one body per neck.
- **Overlay:** `crewtrim`, `vtrim`, `collar`, `strings`, `henley`, `placket`, `plainplacket`, `pocket`, `patch`, `workpocket`, `pouch`, `fit`, `cable`, `ribhem`, `bust`.
- **Add-on (new pixels):** `add:turtle`, a ribbed band up the neck, drawn above the body and under the head.

**Mapping:** collar crew = crew hole + trim; polo (V trim) = V + trim; scoop = deep; turtle = no hole + add-on; open = V + collar points; hood = crew + strings; knitv (square) = square hole. Buttons, pockets, rib, FIT and cable map one to one. Tank cut = tank hole and no sleeves.

**Breasts (user: a feature, shadows and cleavage):** on the body a shade curve under each breast and a soft line between (`torso+bust`), hidden wherever a top covers them, so cleavage shows only in an open neckline; on a top a shade curve under each (`bust`). Triggered by the Female torso piece or a busty top. No silhouette change yet.

**Checked:** all 28 tops old beside new in 3/4, front and behind (`tops_old_vs_new.png`). **Known differences:** pinafore and shirt-and-tie layers not built; old tops have a centre back crease and cables on the back; the hood itself is still the separate drawn hood piece; ribs use the darker inner-line tone so they show on the shade band.

### Tops review, 30 Nov late (released, stage `3k_sleeve_bust`)

**User on the tops sheet:** serviceable but missing character; 3/4 tops sat wrong against the neck; old sleeves had a bit more character; old busty shading was rounder; then: breast shadows looked droopy, make them full; every sleeve had a weird stepped bit at the top, it should be smooth.

**Fixed:**
- **3/4 neck:** the opening had been pushed 1 px to the far side and the far shoulder vanished at the top. The opening is centred on the neck; the far shoulder is part of the body piece (rows 42 and 43 run on to the far arm).
- **Sleeve top:** it is the arm's own shoulder ball one pixel bigger (`rig.SHOULDER_R + 1`), nothing else. Two earlier attempts (copying the top row up, then chamfering it) each left a step; both are gone. Rule: a sleeve's top is never shaped by hand, only by the ball.
- **Short and elbow sleeves** flare one pixel outward over their last four rows and carry a hem line.
- **Breasts:** shadow is a wide crescent under each, thicker toward the outside, inner tip and outer end turning up one row; nothing runs down the sides (that is what read as droopy). Cleavage on the body is one soft line opening slightly at the bottom.
- **Back crease** on every top from behind.

**Offered, not yet done (character pass):** shading that follows form (band rising toward the arms, folds at armpit and waist), hems and cuffs not dead straight, side shading and waist on busty tops. User has not yet said whether to do this before shoes.

**Note for whoever continues:** `wear.py` had an edit from an interrupted turn that was not in the conversation; always diff `mannequin/*.py` against the latest stage folder before patching.

**Character pass on tops (shown to user 30 Nov 22:55, NOT released, awaiting a yes):** switch `wear.CHARACTER`. Computed from the body so every top, body and view gets it: a three-pixel fold running in and down from each armpit; two short creases in from each side at the waist (rows 62 and 65, skipped on short hems); a two-pixel crease at the inner elbow on 3/4 and long sleeves; one pixel off each hem corner; on busty tops, shade up the outside of each breast, thicker lower down. Body marks and sleeve marks are kept apart (`bmark`, `smark`) so a sleeve's crease never lands on the body under it. Source is in `template3.html` and `mannequin/` but the released tool is still stage `3k_sleeve_bust`. Pictures: `tops_character_pass.png`, `tops_character_closeup.png`.

**3/4 collars (released 30 Nov 23:20, stage ****`3l_collar_34`****).** User: 3/4 collars still too far right. Cause: at 3/4 the tool's turned head draws the neck on columns 37 to 46; garments had used 38 to 47 from the mannequin picture. `pack.py` now uses 37 to 46 for every neck-placed thing at 3/4 (and the mirror, 33 to 42, at 3/4 behind). Rule: positions that depend on the tool's own drawn head are measured in the tool, not taken from the mannequin picture. The old collars lean about one pixel toward the near side; the new ones are centred (offered to copy the lean). This release has the character pass switched off (`wear.CHARACTER=False`); the user has not yet chosen between keep, stronger, or drop.

### Necks copied from the originals (released 1 Dec, stage `3m_necks`)

**User:** all the necks need to be a little closer to the originals; they look too sterile.

**What a neck is now:**
- **Opening = the original's own shape.** `wear.NECK_ROWS` holds, per kind (crew, v, deep, square, open, hood) and view (front, 3/4), the first and last bare-skin column of every row, measured off the original drawings in the tool by program. Still cut as a hole from the one high-necked body.
- **Lining as the originals draw it** (`wear.neck_rim`, overlay `top:top+rim_<kind>`): a full-strength line hugging the opening, doubled on the lit side, a shade pixel beside it on the other, a shade band under the bottom. Replaces the trim overlays.
- **Shirt collar and hood collar copied pixel for pixel** (`wear.COLLAR_ART`, add-ons `add:collar_open`, `add:collar_hood`), using a new tone index 5 = the garment's highlight (`shadesOf().hi`). **Turtle neck** is the original's wide ribbed band (18 wide in front).
- Shirts with no recipe (by name) now get the open collar too.

**3/4 neck position, settled by measurement:** columns 36 to 45 at 3/4 (36 to 43 in front). Two earlier values (38 to 47, then 37 to 46) were read by eye off text dumps and were wrong. **Rule: positions are measured by program, never read off a printout.**

**Check:** for nine tops in both views the bare-skin shape of the opening equals the original's, except Plain at 3/4 (one pixel narrower in the original; it shares the V). **Still different by choice:** line and shade tones are the gentler option A, so necks read lighter than the originals. Character pass still off, awaiting the user's choice.

**Camisole at 3/4 (released 1 Dec, stage ****`3n_camisole`****).** User: much better (necks); the 3/4 camisole right side is weird. Causes and rules:
- **Turned, only the near armhole is cut** (`wear.tank_cut(body, sides)`): a far scoop showed the far arm inside the garment as a ragged step. The far side stays a straight edge.
- **Occlusion edges are outlines:** where a body garment (top body, jacket) passes in front of an arm drawn behind the torso in that view, its edge is the full outline, not the lighter inner line (`wear.BEHIND`, set by `pack.py` from the layer order). Inner lines stay for cloth meeting the wearer (necks, hems, cuffs).
- **Armhole edges are outlines:** in the tool's cut code, the edge left by `cut:tank` takes index 3; neck cuts still leave index 4.

**Found, not changed (asked the user):** at 3/4 behind the new body layers the arms the opposite way to the original. The original has the screen-right arm in front and the screen-left arm behind the body; the new body has the reverse. It affects every outfit in that view.

### 3/4 behind, character pass, shoes (1 Dec)

**User:** "ok move forward" with three questions open; taken as yes to all three (each held as a rollback).
- **Stage ****`3o_qb_character`**** (released):** at 3/4 behind the screen-left arm is behind the body and the screen-right arm in front, as the original draws it (pack order, sleeve order, near armhole cut on the right, far shoulder mirrored). Character pass on (`wear.CHARACTER=True`). Tops with no collar of their own use the base top's own V (`NECK_ROWS['plain']`), so Plain matches its original at 3/4. Trouser seat hangs over the top of the hip (`G.hang` to row 82): it had copied the body's rounded hip corner and left a one-pixel notch the hand showed through.
- **Stage ****`3p_shoes`**** (in test):** shoes are the original drawings worn on the new foot. Rule: a shoe defines the foot; below its top edge the leg shows only where the shoe drawing does not cover it at rest (`shoeClip`, a cut with no edge line). Shoes move with the leg by the body shift (`jx` toe). Turned, the tool splits a shoe into heel and toe pieces, each clipped; both are used. Old and new match in all four views for all 16 shoes, and in poses.
- **Bug found and fixed:** `itemPix` returns items as drawn (already mirrored and clipped). `rig2Outline` and the shoe check mirrored them again; for a mirrored ear (Roddy at 3/4) the outline rule could draw it the wrong way round. Both now read as drawn and un-mirror when writing.

**Open, raised with the user:** bare shins and ankles on the new body are wider than the old ones (the old ones were tapered by the limb taper pass), which shows above flats and heels; and at 3/4 the new legs touch at the shin where the old ones leave a gap.

## New body: shading rules audit (stage 3q_shading_rules)

Checked the new body against the shading rules above. Four breaks were found and fixed, all in the tool (template3.html). The mannequin pack did not change.
- **Clothes tones invented by colour mixing.** The Option A shade and line were plain RGB mixes, so the step size changed from colour to colour. They are now picked from the same ramp curve as everything else (shadesOf → shadeCurve), aimed at a 20% brightness drop for shade and 35% for the outline. Measured on red, blue, grey, white and green: shade 20–21%, line 34–35%.
- **Inner lines.** Skin and clothes inner lines now use the tool's own rule: the line moved toward the shade by innerLines × 0.5. The "Softer lines inside the figure" setting now controls the new body too.
- **Overhang shade.** One light from the top left, so a sleeve end, a top's hem or shorts drop one row of shade on the part below. Added as one pass at the end of the item list (rig2Overhang). It is not used within one garment, on overlays, hands or shoes.
- **Chin and hand lines.** Where the head or a hand sits on the body, the edge is softened to the inner line (rig2Outline), matching the original body. The outside silhouette keeps the full outline.

Full test set passed. Released.

## New body: dress, creases, shins (stage 3r_dress_shins)
- **Dress.** A skirt whose name says dress, worn with a top, is now one garment (`top:dress_<length>` in the pack). Above the hips it follows the body, so it has the body's own waist. From the seat down it hangs over both legs, and from the shin down it narrows one pixel each side (a pencil cut). The hem's corners are turned. **Its curves come from the light.** From the front the arms hide the sides, so the lit middle pinches in at the waist and opens again over the hips: half-widths 9, 8, 7, 6, 7, 6, measured from Sophia's dress and scaled to each body. Behind, nothing hides the sides, so the usual rule applies (shade down the right side only).
- **Sweetheart neckline** (`cut:sweet`): strapless. The top edge is on row 46 with a dip between the breasts, and it is cut straight across from behind. Rows were measured from the original. The near breast gets two pixels of shade down its right side beside the dip.
- **Bug fixed.** A comment had swallowed the busty-neck mapping, so busty tops had been guessing their neckline. Lesson repeated: never put a comment in the middle of an expression.
- **Creases.** Drawn as wedges, not single pixels. The armpit fold runs 3, 2, 1 pixels in and down. The waist has one pinch per side, 3 pixels tapering to 1.
- **Shins.** Tapered the way the original legs are. From the knee's own edges, the inner side is 2 pixels in from row 102, and the outer side steps in a pixel at rows 104, 107 and 110. The far leg at 3/4 has its own steps. The foot is placed from the leg before the taper.
- **Trousers.** Regular trousers fall straight from the knee on the outside and keep the leg's own line on the inside. This matches the originals exactly in front and behind, and at 3/4 the legs now separate. Slim trousers follow the tapered leg. Wide trousers are unchanged.

Full test set passed. Released.

## New body: Sophia's chest, shins taken back (stage 3s_chest_legs)
- **Shins.** The taper was taken back out at the user's call: on the merged thighs the narrow shins read as stilts. Regular trousers still fall straight from the knee on the outside.
- **The dress shows her figure against the arms** (`add:dressfit`, an add-on drawn above the arms, dress only, not under a jacket). Every rule below comes from the original drawing.
- The dress covers each arm's innermost column from the chest to the hips. That column is shade, then the softer line from row 70 at the hips.
- At the waist (row 65) it tucks in for one row.
- At 3/4 the far breast carries the outline out past the far side: 1 pixel on rows 48–49, 2 on rows 50–54, and 1 on rows 55–58. The near breast has its own outline 2 pixels in from the near side.
- **Busty crescents follow the original, front view.** Each breast has an inner tip on row 57, a crescent of 6 pixels on row 58 in the darker line tone, and 4 pixels of shade on row 59, which leaves the outer end lit. The extra side shade on rows 52–55 is gone.
- **Busty crescents at 3/4** (`breasts_q`): both breasts sit toward the way she faces. The near crescent is 6 pixels in shade with its outer end dark, and the near breast turns away underneath on its outer side. The far crescent is 5 pixels.
- **Dress light at 3/4.** Lit from 3 pixels past the near arm (4 at the waist, 5 at the hips) to 3 pixels in from the far side, including the far-breast bulge.
- **Dress hem.** The dress ends one row below a skirt of the same length, and its last row turns under 3 pixels from each side, as in the original.
- **Result.** The front matches the original pixel for pixel through the chest and waist. At 3/4 the same pattern sits 1 pixel further right, because the new body's near arm sits 2 pixels right of the old one.

Full test set passed. Released.

## New body: rounder 3/4 chest (stage 3t_round_bust)

At 3/4 each breast is shaded as a round form under the one top-left light. The shade is a crescent: thin where the form faces the light, wider round its lower side. Nothing is drawn as a straight band or a flat slab.
- **Near breast.** The outline shows only on the lower half, where the form turns away; above that it is soft shade. It arcs in along the underside, stepping 1, 1, then flat, and fades to shade as it reaches the cleavage. A band of shade runs just inside the arc and widens toward the bottom. Under it there is a short cast shadow on the body.
- **Far breast.** The side shade widens from 2 pixels at the top to 7 at the bottom (`DRESS_FARW`). Its underside crescent joins that shade, with a short cast shadow under it.
- **Busty tops.** They use the same 3/4 pattern (`breasts_q`).

Full test set passed. Released.

## New body: jackets (stage 3u_jackets)

Rebuilt from the original jackets, measured pixel by pixel. The big shaded band across the bottom is gone, since the originals don't have one. The exception is the waistcoat's lower part, which the originals do shade.
- **Light.** Each panel is shaded 2 pixels down its right side. Where an arm lies over a panel (the right panel from the front), the shade runs beside the arm. From behind there is also 1 pixel of shade down the left side.
- **Open** (suits, coats, Shed's and Timi's waistcoats, overalls). A straight opening the width of the neck, columns 36–43 from the front and wider at 3/4 (columns 38–50), showing what is worn underneath. A lapel crease runs 5 pixels in from the opening on the left panel, rows 43–58. The pocket flap is a shade row 5 rows above the hem (row 93 on a long coat). The collar rises a row beside the neck.
- **Waistcoat / vest.** A V closing at about row 55, a closing line with buttons beside it, the lower part in shade, and a 4-pixel notch between the two points at the hem.
- **Zip-up.** A round neck cut where the neck is (it does not shift at 3/4), a 2-pixel zip line, a standing collar, and a ribbed hem (5 shade rows with a lit rib every third column).
- **Denim.** The neck V narrows to a 4-pixel straight opening by row 47. There is a chest pocket with a flap on each side and a waistband 4 rows above the hem.
- **Back.** A collar band across the back of the neck with its lower edge as a soft line, a seam down the middle, and a shade row above the hem.
- **Lengths.** Waist 75 (new), hip 81 (was 78), thigh 90, long 104.
- **Choosing the style.** Denim and zip-ups go by name. Otherwise the tool reads the worn jacket's own drawing: if it shows what is underneath down the middle at rows 66–72 (below the deepest V the originals draw) it is open, otherwise it closes like a waistcoat. All of the jacket's pieces count, because from the front the tool draws a jacket as two mirrored halves.

Full test set passed. Released.

## New body: jackets are the original drawings (stage 3v_jackets_original)

The user's verdict on 3u: generated jackets were far from the originals, flat, and lost their character and features. **Lesson: when a garment's character lives in hand-drawn detail (lapels, pockets, patches, highlight edges, the depth of its light), it is not rebuilt from rules. The original drawing is worn on the new body**, as the shoes already are.
- **What changed.** A jacket keeps its original item (all views, every body's own drawing) and is sorted into the new body's layer order as `jkt:jacket`. The new body is the same shape as the old where a jacket sits, so it fits without moving.
- **What is under a jacket stays inside it.** Within the jacket's rows (from 4 below its top, so the collar and shoulders keep their own line), the top's body, the trouser seat and a skirt show only inside the jacket's outline per row, its opening included. This is the same idea as the shoe defining the foot.
- **A jacket casts its hem shade** on what lies beneath (`rig2Overhang`), because it is a garment piece.
- **Removed.** The generated jacket pieces are no longer made or packed (the pack is about 0.3 MB smaller). `wear.jacket` is kept for reference only.
- **Checked.** All 14 jackets in three views, the cast, a big pose, and the big body.

Full test set passed. Released.

## New body: round limbs, jacket tones, the far side (stage 3w_limbs_far_jacket_tones)
- **Limbs were flat because of an early choice.** The body shaded only beside outer outlines "so a symmetric view stays symmetric". The light is from the top left, so it is not symmetric, and the rule is that each part is shaded down its right side. Now every limb piece, and every sleeve and trouser leg, has shade inside its own right edge: 1 pixel, or 2 on a piece 10 or more wide (`side_shade` in rig.py, used by the body and by clothes). It is drawn on the piece itself, so it travels with the limb when posed. The trunk is unchanged.
- **Worn jackets take the body's tone and line rules** (`rig2Worn`). The drawing uses exactly three colours: main, the old shade and the old dark line. The shade and line are moved to the garment steps (20% and 35% on the colour's own curve). A line inside the figure becomes the softer inner line; on the outer edge it stays the full line. The drawing itself is untouched. Jackets drawn in their own colours (tint none) are left alone.
- **The far side at 3/4, front and behind** (`rig2Far`). The far arm and far leg are slightly darker, with whatever is on them: sleeve, trouser leg, hand, shoe. Which side is far is read from the body's own layer order (the arm drawn before the torso, the leg drawn first). It is one pass laid over the finished pieces, not a reshade, so it works the same on generated pieces and on original drawings, and it follows the limb in any pose.
- **How the far side darkens** (`farShade`). Every colour steps down its own shade curve, so skin goes warmer and deeper, not grey. The step is `FAR_STEP` = 0.94, which keeps 94% of the lightness. The old far-sleeve rule (88%, lightness only) read too strong and went grey on skin.

Full test set passed. Released.

## New body: trousers and leg artwork (stage 3x_trousers)

The user found the legs weird: pinstripes clashing, pixels missing, the front calf gap too wide, and Frank's reading as one leg. Each was a rule being broken.
- **A seam is a line inside the figure, so it is the softer inner line** (it was shade). In shade tone the seam between Frank's two legs vanished among his stripes. This applies to every seam, including sleeve to body.
- **A woven pattern has its own tone.** It is half the shade's step, on the colour's own curve (tone 6). A stripe on shade is the inner line. Stripes never read as shade, and they carry on through shaded areas.
- **Regular trousers hang.** Below the hip's curve (row 88) the outside falls straight; it does not step in again at the knee. Below the knee the inside falls straight too, so the two legs stay together with a seam between and no gap. Slim trousers still follow the leg. Wide trousers are unchanged.
- **The suit crease is one column per leg**, set where the thigh is plain, so it no longer wanders at the knee. It is left off patterned cloth, where the stripes already do the job.
- **Limb shade follows the whole limb.** `side_shade` takes its edge from the upper and lower piece together. Taken from each piece alone, the shade curled round the round joint discs and left small marks at every knee and elbow. That was my own regression from the stage before.

Full test set passed. Released.

## New body: sleeve fits (stage 3y_sleeve_fits)

The tool's sleeve has a fit and a print that the new body ignored: every sleeve was the same tube. Each fit is now its own shape, after the original sleeves.
- **Regular.** The arm let out a pixel (as before).
- **Fitted.** The arm's own shape, with a shoulder cap one pixel smaller to match.
- **Tailored.** Let out, with the outside falling straight from a squared shoulder.
- **Baggy.** Let out and widening down the forearm (outside by 2, inside by 1), gathered back in at the cuff. A short baggy sleeve just stands wider.
- **Stripes print.** Horizontal stripes every third row in the full shade tone. A printed stripe is bold; a woven pinstripe keeps its half-step tone.
- **Pack keys.** `top:<length>~<fit>|<hem>` for the three new fits; regular keeps the plain key. Sleeve ends (cuff, rib, roll and so on) are made per fit so they sit on the right width.
- **Pack size.** Identical pieces are now stored once: a duplicate is a pointer (`=key`) that the tool follows once on loading. With the three new fits the pack is 2.4 MB (3.5 MB without pointers; it was 1.95 MB).

Checked on the cast and on 16 random looks across all body types. Full test set passed. Released.

## New body: sloped shoulders and shaped sleeves (stage 3z_shoulder_slope)

The user's read: front and back torsos too square, and the old 3/4 sleeves had more character. The user suggested the shoulder comes in, the upper arm angles out a few degrees, and the forearm drops straight. Measuring the original sleeve's outer edge confirmed it: 26, 25, 24, 23 over the first rows (one pixel out every two rows), then 22 for the hang, then back to 23 at the wrist. The new body reached full width within two rows of the neck and ran straight to the hand.
- **The slope is drawn into the arm's resting shape, not turned at the joint** (`SHOULDER_SLOPE` in rig.py). The arm's outer side sits 2 pixels in for its first three rows, 1 in for the next two, then at full width. A 7-pixel limb turned 3 to 5 degrees comes out jagged, and every pose angle is measured from rest, so the pivots and angles stay as they are.
- **The sleeve follows it.** Over the shoulder the sleeve lies on the arm's own outline (its cap is clamped to the slope). For four more rows it stays on the arm's edge. Then it is let out one pixel down to the cuff, where its last four rows come back in to the arm. The measured outline now equals the original's, row for row, front and 3/4.
- **Sleeve fits are regular and baggy on this body.** Fitted and tailored draw as regular: the extra widths and heights caused more trouble than character. Stripes stay a pattern that goes on any sleeve.
- **Hem corners are rounded**: two pixels off the last row, one off the row above.

Checked on the cast, raised-arm poses, and bare arms. Full test set passed. Released.

## New body: the waist on tops (stage 4a_waist)
- **A top is not a box.** It still hangs from the chest, but over the rows where the body itself is narrowest it comes in one pixel each side, and it goes back out over the hips. On the regular body that is rows 62–68. The thin body tapers over its own narrowest rows.
- **Taken from the body, not a fixed number.** The taper only happens when the body's narrowest rows are at least 2 pixels narrower than its chest. The big and pregnant bodies have no waist, so they get none. A top that ends at or above the waist (crop) is left alone.
- **Where it shows.** From behind and wherever the sides are bare (short sleeves, sleeveless). Under long sleeves the arms cover it.
- **Far shoulder at 3/4.** Its two top rows now end inside the row below (following the shoulder slope). One pixel had been sticking out since the sleeve cap began to slope.

Full test set passed. Released.

## Stage 4b: cast tops worn as their original drawings (1 Dec 2026)

On the new body, the main cast now wear their original top and sleeve drawings in their own colours; every other top is still generated. Rollback: stages/4b_cast_tops.

**What is worn as an original, and how it is decided.** A top, or its sleeves, is worn as its original drawing when its slot carries hand-picked shade or line colours (shadeMid, shadeDark or shadeHi with smart tint: the test is customShades, wrapped as rig2Own). It is decided per garment, the top by its own slot and the sleeves by theirs, so a cast top goes with it onto any character, and a cast member put in a plain catalogue top gets the generated one. The character-only flag was not used: the cast presets load as a Plain top plus a recipe and Full or Coat sleeves, so the flag misses Frank, Charles and every sleeve. All six cast outfits with tops and sleeves carry hand-picked colours; 0 of 300 random looks do.

**Sophia's dress stays generated.** A top worn with a dress skirt is one made garment and is never worn as an original. Sophia is pixel-identical to the previous build in all four views.

**Cast colours are kept.** Worn tops, sleeves and jackets keep the artist's shade and line colours. The 20% and 35% tone rule is not applied to them.

**Fitting is by cutting, never by redrawing.**
- Sleeves move sideways with the arm bone they ride on (the body's jx offset), and the far sleeve at 3/4 takes the body's far-side step once (the old darker back sleeve is skipped).
- Under a jacket, the worn top shows only inside the jacket's outline, in every row of the jacket, so a tee no longer stands out past the jacket's shoulder.
- Within the worn top's rows, trouser hips show only inside the top's outline.
- Under a worn top with sleeves, the torso and hips show only inside what shows of the top.
- An arm shows only inside the outline of the sleeve piece on its own bone; a sleeve that ends within 3 rows of the wrist covers it.

**The shoulder join.** The old sleeves were drawn for a square shoulder with the top laid over their inner edge. On the sloped shoulder the sleeve lies over the top, which left a 1 px notch. Rule: above the shoulder joint, an opening 1 or 2 px wide in a row, with the sleeve on one side and the sleeve, the jacket or the worn top on the other, is closed in the sleeve's own colours (its line where it is open above, else its main tone). The piece rides on the upper arm.

**The elbow.** Where a sleeve runs past the elbow, the round joint ends of the upper arm and forearm that the sleeve pieces do not cover are drawn as cloth in the sleeve's colours, under the sleeve pieces, so no skin shows when the elbow bends.

**Kept from the old line and light pass, for worn tops only.** From behind, the crease down the back is laid over the top in its own shade. The main tone just inside the top's right-hand line takes its own shade. An island of 1 or 2 skin pixels shut in by the top's cloth takes the colour of the cloth beside it.

**Measured.** Cast on four bodies, both heights, four views (224 renders): 0 new shoulder notches on any cast top, 0 torso or arm skin beside a top or sleeve; 839 flagged pixels of the previous build are gone. Small skin islands across rest and four arm poses, regular and big bodies: 292 before, 152 now; at rest on regular bodies Frank, Lauren, Timi and Roddy went from 8, 7, 3 and 10 to 0. Random looks with no cast garment: 64 looks, 192 images, pixel-identical with auto-blink off. Full test set passed: 30 sections, 0 FAIL, code 37, versions 0, fit checks all passed, errors none.

**Known and left as is.** On the big body a wrist pixel shows between a full-length cuff and the hand, as it does on bare arms. A character outside the cast in the catalogue Zipup jacket still shows torso skin beside the jacket from behind (44 px straight behind, 13 px at 3/4 behind, regular body; Suit, Longcoat and Denim show none). That is older than this stage and was left so pictures outside the cast did not change.

**Build scripts.** A quick build (cleanup/rebuild.sh) now writes only the test build. gen3.py takes its output path and has no default, and only release.py writes the delivered tool.

### Cleanup pass (stage `4c_cleanup`, released 1 Dec)

Three small defects. Two are fixed; the third was left alone because today's body shows it the same way. The 7 cast members at rest are pixel-identical in all four views. Of 16 random looks, 5 changed: 3 wear a jacket, 2 are on the big body. Full test set passed: 30 sections, 0 FAIL, code 37, versions 0, fit checks all passed, template errors none.

**Skin beside jackets, from behind and at 3/4.** From behind, the new torso is a pixel wider on each side than the old torso the jackets were drawn for. The old rule cut only the top, the trouser seat and the skirt to the jacket's outline. The bare torso was never cut, so skin showed beside the jacket: 46 px from behind and 15 px at 3/4 behind on the Zip-up, with or without a top. The rule now covers the bare torso, hips, bust and the made top too. Where they would lie over an arm, the arm shows. At the edge of the figure, nothing shows. The jacket still does not fill a gap between itself and an arm (an armhole, the gap at the waist), so the top or skin shows there, as in the original drawings. Before, a made top cut in such a gap left skin there; now the top shows. The trouser seat and skirt keep the whole outline, so no trouser specks appear in the waist gap. Checked on all 14 jackets × 8 bodies and heights × 4 views, with and without a top. Body and under-layers standing out past the jacket went from 6,908 px to 0 in total (the Zip-up across all bodies: 96 to 0 at 3/4 behind, 674 to 0 from behind). Front views did not change, apart from top replacing skin in the gaps.

**Wrist pixel on the big body.** The drawn hand was moved by the shift of the arm pivot. On the big body the tool's own pivots sit a pixel off the hand and arm it draws, so the hand landed a pixel off the arm. That left 3 px of forearm on the inner side between cuff and hand, per hand, in front. The hand is now moved by the gap between its own centre and the arm's centre line (pack `jx` `armL_hand` / `armR_hand`; PIVOTS rule 6). This is the same number as before for regular, thin and pregnant; only the big body moves, by a pixel, in every view. From the front, the forearm also now reaches no further toward the body than the hand's first row. Every original front drawing does this, and it removes the big body's last inner pixel. The originals from behind and at 3/4 do show the arm there, so those views keep it. Big body, front: forearm beside the hand went from 1 outer + 3 inner px to 3 outer + 0 inner per hand, matching the original big drawing exactly. Front and back match the original; regular, thin and pregnant are unchanged in every view at rest and posed.

**Frank's raised short sleeves.** Not changed. With arms up and arms out, today's body shows the same square block (8 to 10 px wide, about 10 rows), with the same jagged lower edge. A made short sleeve on the new body is just as rectangular. It is how a short-sleeve drawing turns, not a fault of the pivot, the hem or the shoulder join.

## Stage 4d: New body button

A button labelled "New body: on" or "New body: off" now sits in the toolbar above the stage, beside "Stage only". It is visible in normal character editing (not only when saving to the whole template). One click flips the new-body switch for the current character and redraws; because it is an ordinary click, undo and redo record it like any other change. The button is refreshed every time the screen is redrawn, so it is right after loading a character, applying a cast preset, undo or redo, and moving the slider in Advanced, Shading. The slider still works; its hint now says the button is the same switch. Drawing is unchanged: the seven cast members come out pixel for pixel the same in four views. Saved at stages/4d_body_button.

## Stage 4e: cast trousers worn as their original drawings (1 Dec 2026)

On the new body, Roddy, Charles, Frank, Timi and Darrick now wear their original trouser drawings; every other pair is still generated. Rollback: stages/4e_cast_trousers.

**What is worn as an original.** Trousers are worn as their drawing when the hips slot (where the trousers' state lives) carries hand-picked shade colours, the same customShades test as tops, and the pair is full length. The five cast pairs pass; 0 of 400 random looks do (none has hand-picked colours on the hips, thighs or calves). Lauren fails only on length: her shorts are the catalogue Classic cut to shorts by the recipe, and the only drawn part of her lower body is her bare legs, which the new body draws itself, so her shorts stay generated. Sophia has no trousers (bare legs and a dress) and is pixel-identical to the previous build in all four views; so is Lauren.

**Which drawing.** The drawing is taken as the original body shows it: after the ankle taper and the old line and light pass, which the new body's own pieces skip. Without them the calves differ from the original by 28 to 44 px each and the pieces by 10 to 50 px more.

**Fitting.**
- Each leg moves with its foot by the shoe's shift (2 px for the near leg at 3/4, 0 elsewhere), so hems stay on the shoes; the seat stays put. A seat pixel left on the figure's edge by that move takes its line colour (the seat's bottom corner beside the near thigh at 3/4).
- From behind, where the tool holds each leg as one piece, the leg is cut at the knee pivot so it bends.
- The old order among trouser pieces and shoes is kept: near leg over far leg, Roddy's tall boots over his trouser legs, Timi's turn-ups over his trainers.
- The body is cut to the trousers: a leg part shows only inside the trouser piece on its own bone; past that piece's end (at the hip and the knee) it shows inside the piece it meets and is drawn there as cloth, so a bend shows cloth, not skin. The hips and torso show only inside the seat in the trousers' rows. Between a hem and the top of the shoe nothing of the leg shows.

**Far leg.** At 3/4 front the cast drawings already draw the far leg in the shade colour, so the body's far step is not laid on again; at 3/4 behind the drawings do not, so the body's step is applied once. Far shoes keep the body's step as before.

**Measured.** Body pixels showing outside a worn pair, 5 cast × 4 bodies × 2 heights × 4 views, at rest and in 3 leg poses (walk, raised knee, bent knee): 0 at rest; posed, 2 edge pixels at half opacity from the canvas's edge smoothing. The same with a generated top, no jacket and an added jacket. Enclosed background holes are unchanged from the previous build. Below the hands the cast now differ from the original body by 11 to 48 px front and behind (previously 152 to 513) and 293 to 398 px at 3/4 front (previously 481 to 609), the rest being the 2 px leg shift and the far shoe. 64 random looks, 192 images: pixel-identical to the previous build. Full test set passed: 30 sections, 0 FAIL, code 37, versions 0, fit checks all passed, template errors none.

**Left as is.** From behind, a deep knee bend shows the straight cut across the trouser leg over the cloth under it, with no drawn fold. At 3/4 the near leg sits 2 px further over the far leg than in the original drawing. At 3/4 behind the far leg is a step darker than the original shows. A faint skin fringe at the sole of a raised shoe (posed only) is older than this stage.

## Stage 4f: short is a real body (2 Dec 2026)

On the new body, a short character's clothes are now made on the short body instead of being regular clothes with ten rows cut out. Regular height and today's body are unchanged. Rollback: stages/4f_short_body.

**One table of rows per body.** `mannequin/landmarks.py` is the only file that says on which row a part of the body sits. The body art, the rig and every garment name their rows from it: a landmark, a landmark plus a few rows, or a span between two landmarks. Thin, big and pregnant share the regular table (measured: same rows).
|  | 

Landmark | 

Regular | 

Short
|  | 

Head top | 

13 | 

27
|  | 

Neck top | 

39 | 

49
|  | 

Shoulder line | 

42 | 

52
|  | 

Arm top | 

45 | 

55
|  | 

Shoulder joint | 

47 | 

57
|  | 

Chest | 

50 | 

60
|  | 

Armpit | 

52 | 

62
|  | 

Bust line | 

58 | 

66
|  | 

Elbow | 

62 | 

71
|  | 

Waist | 

65 | 

73
|  | 

Navel | 

69 | 

76
|  | 

Waistband | 

71 | 

78
|  | 

Torso end | 

75 | 

82
|  | 

Wrist | 

76 | 

83
|  | 

Hip | 

82 | 

89
|  | 

Crotch | 

84 | 

91
|  | 

Hand end | 

85 | 

92
|  | 

Knee | 

97 | 

100
|  | 

Ankle | 

111 | 

111
|  | 

Floor | 

117 | 

117

**How short is built.** A height is a row map of the regular figure. Short takes out rows 54 and 55 (chest and upper arm), 69 (waist and forearm), 87 to 90 (thigh), 103 to 105 (shin), and drops the head 14. Those rows are taken out of the whole limbs and trunk first; only then is the figure cut at the short body's own joints, so every joint disc is round. The short table is the regular table carried through the row map; it is not typed. The elbow is placed by its own rule, halfway down the short arm: row 71, where the row map alone gives 70. Against 4e the bare short body is pixel-identical except the two arm pieces on rows 65 to 75.

**What comes back whole on short characters.** Chest pockets and the FIT print (5 rows; 3 before), the henley (10 rows; 9), evenly spaced placket buttons, the cable knit, the hoodie pouch (8 rows; 7), the rib hem of a waist-length top (2 rows; 1), the armpit fold's last row, the rounded hem corner, the round trouser knee.

**Four look choices** (each is one line in the generator and can be overruled; shown in short_look_choices.png):
|  | 

Choice | 

Chosen | 

Before
|  | 

Shorts, mini skirt, mini dress | 

Mid-thigh, as on regular: rows 95, 94, 95 | 

Row 93, two rows under the crotch
|  | 

Flared skirt | 

Four evenly spaced steps down the thigh, then every third row; knee hem 31 wide | 

Same width, two steps on one row
|  | 

Trouser crease | 

Starts just above mid-thigh, row 94 | 

Row 89, above the short crotch
|  | 

Breast art on the shorter chest | 

Unchanged: two plain middle rows left out, top and underside whole | 

The same

Also: pockets and the print are counted up from the bust line, and a short sleeve is a share of the short arm (one row longer than before).

**What the tool reads from the pack.** Each pack entry now carries `cut` (the rows taken out), `head` (the head's drop), `joint` (the row of each joint), `lm` (the landmark table) and `piv` (the rig's absolute pivots, for the record) beside `order`, `dx`, `jx` and `parts`. For the new body the tool takes its row map and joint rows from the pack (`hMap`, `rig2Short`, `hJointY`); `heightFit` still fits worn original drawings with that row map; the jacket-open test uses the body's own waist rows. Today's body keeps the tool's own numbers.

**Checked.** Regular-height pack entries: 4 bodies, 1420 pieces each, byte-identical in the old fields. Moving the figure and the table 3 rows moves all 11,360 pieces 3 rows and nothing else. Renders against the previous build: today's body, 56 cast pictures at both heights, identical; new body at regular height, 28 cast and 160 random-look pictures, identical (a few back views differ in the back of the head, which also differs between two runs of the same build). Frank and Timi at short height are pixel-identical at rest in all four views; posed, only the arms differ, from the elbow row. Of the cast only Lauren changes (her shorts). Pack 1,888,663 to 1,930,785 bytes. Full test set passed: 30 sections, 0 failures, 37, 0, fit checks all passed, no errors.

## Stage 4g: review fixes (2 Dec 2026)

Three of the four defects an independent review found in 4f are fixed at the source; the fourth (Sophia's dress line over a moving arm) is open and needs a decision. Today's body is pixel-identical. Rollback: stages/4g_review_fixes.
|  | 

Finding | 

Cause | 

Fix | 

Measured
|  | 

F1: worn cast jackets and tops lost their inner tone and shade | 

A worn drawing in the artist's own colours got no line and light pass on the new body: rig2Worn only matched jackets tinted from one colour | 

rig2Worn passes such a drawing (jacket, top, sleeves) through the tool's own pass (despeckle), worked out on the new figure. No tone is changed: the pass uses only the drawing's own colours | 

Line colour inside the figure: 0 px in every view for Roddy, Charles, Darrick, Timi, Frank (was up to 254). Inner tone, front view, original / 4f / now: Roddy 265 / 0 / 254, Charles 186 / 0 / 185, Darrick 240 / 0 / 211, Frank 103 / 0 / 101
|  | 

F2: a pixel of arm outline at each shoulder corner of made sleeves | 

The sleeve cap was clamped three pixels in on the arm's first row, where the arm is two in | 

wear.py reads the slope from rig.SHOULDER_SLOPE, so the cap lies on the arm's outline | 

284 px in 192 of 320 rest frames, now 0 on sleeved tops. Pack: only upper-sleeve pieces differ, 2 to 4 px each
|  | 

F5: slit between Timi's bent forearm and body at short height | 

The short body's elbow is one row below where the row map puts a worn drawing's own elbow, so the forearm sleeve's round end stood a row high | 

elbowSplit cuts the worn forearm sleeve at this body's elbow and moves its round end onto the joint, under the upper arm's cloth | 

Slit gone in front, behind and 3/4 behind. Rest picture unchanged. Regular height untouched

Jackets tinted from one colour still follow the shading rules: on all 14 jackets, regular and big body, four views, no line colour inside the figure and an inner tone in every view.

Open, F4. The dress's figure line (add:dressfit) is a fixed overlay above the arms, right at rest but lying across an arm that moves. The blended column beside it has a second cause: made pieces are cropped tight, so a turned piece's edge is smoothed by the canvas, where today's arm drawings have a clear column beside them and turn crisp. Each clean fix changes more than Sophia's walk (the rest look, raised arms, or every posed frame), so none was released.

Known and unchanged: a worn drawing's shade is worked out at rest, as on today's body, so a lifted arm leaves the pixel or two of shade it dropped on the jacket.

## Stage 4h: dress line and Lauren's shorts (released 2026-12-02)
- Sophia's dress line (`add:dressfit`) now sits under the arms in the front and 3/4 layer order, right after the dress body. A swinging arm no longer has the line drawn across it. At rest from the front the line is hidden behind the arms' inner column; arms raised unchanged. Applies to every dress with the overlay.
- Cast shorts are now worn as original drawings, like cast trousers since 4e: `rig2Own('trs')` accepts any length. Each worn leg keeps its drawing down to the hem (found by colour); the new body's legs show below it; the inner side of each bare thigh is cut to the drawn thigh edge down to the knee, so Lauren's thigh gap is back. Shorts silhouette vs original: 22-32 px off before, 0 now.
- Decision on record: soft blended edge pixels on rotated limbs do not matter (the art is shown at high resolution).
- Round signed off. Carried into the children's bodies round: small holes (Roddy cuffs, Darrick collar, Sophia hair/shoulder, between legs on Charles and Timi), three random-look oddities (detached shoe under a maxi skirt on a raised knee, waistcoat edge outside a sleeve, hightop collar beside a trouser hem), worn-drawing shade left behind when Timi raises her arms.
- Delivered tool md5 178213678baf069d22525066f9e4a755; rollback stages/4h_dress_shorts.
