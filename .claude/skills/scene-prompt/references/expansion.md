# Expansion: from a normal prompt to a locked prompt

The person writes one line. The model needs three hundred words. This file is how to get from one to the other without guessing and without padding.

The benchmark is the hotel-hallway POV prompt the person shared: two generations, about 350 words each, every noun pinned, every risk locked, every second accounted for. Every prompt this skill writes should be that dense. Not that long for its own sake: dense. If a word isn't visual, timed, positional or a lock, it goes.

## Step 1: Pick the blocks the scene needs

Ten blocks exist (`anatomy.md`). A scene uses a block only if the block has something to guard. Ask one question per block:

| Block | Use it when... | Skip it when... |
|---|---|---|
| Format | Always | Never |
| Continuity | The generation is Part 2 or later of one take | It's a single generation |
| Viewpoint | Always; but the *kind* changes (held / mounted / virtual / flat) | Never; a flat shot still says "no camera move" |
| Space | There is a room, a place or a surface | Pure abstract or flat; use composition instead |
| Subject | Something must stay recognizable start to end | Never; even abstract shots have a material |
| Locks | Each named risk the scenario carries | A risk the scene can't have (no FACE LOCK without a face, no POV LOCK without a holder) |
| Look | Always; photoreal or made, never both | Never |
| Action | Always; actors can be light, liquid, weather, camera | Never |
| End state | Always | Never |
| Audio | The target model makes sound | It doesn't, or audio is added later; then write `AUDIO: none` or omit |

Write the block map down before the prompt: `Using: Format, Viewpoint (mounted), Space, Subject (product), PRODUCT LOCK, NO TEXT LOCK, SURFACE LOCK, Look (photoreal studio), Action, End. Skipping: Continuity (one take), POV and FACE (no person), Audio (added later).`

## Step 2: Climb the ladder for every block you kept

Every vague word in the person's line sits on the bottom rung. Climb each one to the top. The top rung is what the sample does.

| Rung | Example: "hotel" | Example: "perfume bottle" | Example: "mountains" |
|---|---|---|---|
| 1. Category | a hotel | a perfume bottle | mountains |
| 2. Kind | a small hotel entryway | a square glass perfume bottle | a mountain village at sunrise |
| 3. Parts with visual modifiers | wallpapered wall, framed picture, dark wooden door, warm corridor | thick clear glass, faceted gold cap, pale amber liquid | terraced rice fields, red-tiled roofs, a white chapel, two pine ridges |
| 4. Screen positions | wall on the LEFT, picture beside her head, door and corridor to the RIGHT | bottle centered, cap catching light from upper LEFT, shadow falling RIGHT | village lower-LEFT, chapel on the ridge upper-RIGHT, sun rising behind the far ridge |
| 5. Duration and rule | she stays in this doorway spot the WHOLE video | the bottle never moves; only the light and camera move | the chapel stays on the RIGHT ridge in every frame |

Rung 5 is the one most prompts miss. A position without a duration holds for two seconds.

## Step 3: Answer the specificity questions

For each kept block, answer these. If the person didn't say, choose a sensible default, write it down, and show it to them with the prompt.

**Format.** Aspect? Exact seconds per generation? One take or several joined?

**Viewpoint.** Which kind? Held: who holds it, how far, standing or sitting? Mounted: which rig, height, angle? Virtual: which move, and does it pass through anything? Flat: confirm nothing moves but the drawing. Then: the one move, its speed, and that it lasts the whole take.

**Space.** What's LEFT, RIGHT, behind, in the foreground? What is the anchor object? Where does the subject stay? What is the space empty of (people, cars, text)?

**Subject.** Which 5 to 8 features can the model lose? For each, the visual modifier (`round rose-gold glasses`, not `glasses`). Which side for anything asymmetric? What scale?

**Locks.** For every risk: what's the invariant, in positive words? What's the one allowed exception (`the only parts of him that may enter...`)? Does it need "including the final close-up"?

**Look.** Photoreal: device, light source with direction, texture, and what it is not. Made: medium, line, fill, materials, palette, frame-rate feel.

**Action.** Per beat: seconds, actor, verb that paints, direction of entry, the detail that makes it visible (`dark navy sleeve`), and what the other actors do meanwhile.

**End state.** Final framing, final pose or state, where every locked element is.

**Audio.** Words in quotes and language, tone, room sound, music yes or no.

## Step 4: Write it in the sample's grammar

Ten habits from the sample. Use every one that applies.

1. **Every noun gets a visual modifier.** `a dark wooden door`, not `a door`. `round rose-gold glasses`, not `glasses`.
2. **Every position is in screen terms.** `on the LEFT side of the frame`, `from lower-left`, `to the RIGHT`.
3. **Every state gets a duration.** `the WHOLE video`, `in EVERY frame`, `once his hand touches her, he never leaves`.
4. **Say what the camera IS, then what it isn't.** `The camera IS the boyfriend; she is NOT holding the camera.` The positive first, one negative to close the gap.
5. **Every lock names its exception.** `the only parts of him that may enter the frame are his right hand in a dark navy sleeve and, when she leans in, his navy-shirt chest.` An exception stated is an exception the model won't invent.
6. **Every entrance has a direction and a description.** `his right hand (dark navy sleeve, from lower-left)`.
7. **Important facts appear in two or three blocks.** Glasses sit in SUBJECT, in GLASSES LOCK, and in the final close-up. Repetition is how the end of a long prompt keeps the start.
8. **Name the failure as the lock's title.** `GLASSES LOCK`, `PRESENCE LOCK`, `FACE LOCK: her face never drifts Western or into a different person`. Short, scannable, one per line.
9. **Beats are seconds, actor, verb, detail.** `0-2.5s his right hand rises and gently touches the side of her NECK; she smiles shyly and her hand rises to hold his hand there.` Both actors accounted for in each beat.
10. **The look names what it is and what it is not.** `real phone video look: warm amber light, soft focus, natural skin texture, no studio light, no sharpening.`

## Step 5: Density check

Read the prompt against the person's original line. Every word of theirs should have climbed to rung 4 or 5. Then:

- [ ] Count the nouns. Any without a visual modifier? Fix.
- [ ] Any position without LEFT, RIGHT, center, foreground or background? Fix.
- [ ] Any state without a duration? Fix.
- [ ] Any lock without its exception, where an exception exists? Fix.
- [ ] Any beat without seconds, or with an actor doing nothing? Fix.
- [ ] Is the most important locked element in at least two blocks, including the end? Fix.
- [ ] Any sentence that isn't visual, positional, timed or a lock? Cut it.
- [ ] Any block present that guards nothing in this scene (a FACE LOCK on a landscape)? Cut it.

## Before and after, side by side

**Normal prompt:** `a girl leaning on a wall in a hotel talking to her boyfriend, POV`

**What expansion added, block by block:**

| Block | Normal | Expanded |
|---|---|---|
| Format | (none) | Landscape 16:9, ONE single continuous take |
| Viewpoint | POV | boyfriend-POV handheld phone at arm's length, gentle sway; the camera IS the boyfriend; she is NOT holding the camera |
| Space | a wall in a hotel | small hotel entryway at night; wallpapered wall on the LEFT, framed picture beside her head, dark wooden door and warm corridor depth to the RIGHT; she stays in this doorway spot the WHOLE video |
| Subject | a girl | the woman in the reference image, EXACT same person in every frame, plus 10 named features |
| Locks | (none) | REALISM, SUBJECT, FACE, GLASSES, POV, PRESENCE, each with its exception |
| Look | (none) | real phone video, warm amber light, soft focus, natural skin texture, no studio light |
| Action | talking | 0-3s she talks softly and sweetly in Indonesian to the camera, lips moving naturally... |
| End | (none) | the final close-up, glasses still ON |

Full worked expansions for every scenario: `scenarios/`.
