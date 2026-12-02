# 12. Morphs, transitions, match cuts

**Use for:** one thing becoming another; product to world; before to after; the transition between two scenes in a film.

## Block map

- **Using:** Format, Viewpoint (shared by both states, locked or one shared move), Composition (the main shape's position and size), Subject (start state and end state, each described), Locks (COMPOSITION, ONE PATH, NO FADE, NO THIRD OBJECT, STYLE), Look (the same family as both scenes), Action (what becomes what, in order), End (the end state, matching the last frame), Audio (optional transition sound)
- **Skipping:** Continuity (a morph is always its own generation; never split one), FACE and POV unless a person is morphing.
- **Inputs:** a first frame and a last frame, made to match: same position, size and angle of the main shape.

## Questions to answer

- What is the main shape both states share? A circle, a vertical line, a horizon?
- What becomes what, part by part? Name every mapping.
- What's the order of the transformation over time?
- Same look family on both sides? If not, the morph also changes style, so name that too.

## Traps

The model crossfades instead of morphing; a third object appears halfway; the main shape pumps in size; the style flips abruptly.

## Example

**Normal prompt:** `the phone turns into a city skyline`

**Assumptions:** first frame: a generic black phone lying screen-up on a desk, top-down; last frame: a top-down city at night, its main avenue aligned with where the phone was; 16:9; one generation; UI on the phone screen is blank and added in code before and after.

```text
Landscape 16:9, ONE single continuous transformation, 6 seconds, from the first reference frame to the last reference frame; no cut, no crossfade, no dissolve. Top-down camera, locked directly overhead, with ONE very slow continuous rise across the whole take, as if lifting from the desk into the sky.
START STATE (first frame): a generic black smartphone with a blank dark screen lies screen-up at the exact center of a dark walnut desk, its long side running from the bottom to the top of the frame, about one third of the frame tall.
END STATE (last frame): a city at night seen straight down from high above, a single wide, brightly lit main avenue running from the bottom to the top of the frame at the exact center, exactly where the phone was, the same width the phone was, with dark blocks of buildings dotted with warm window lights on both sides.
COMPOSITION LOCK: the long vertical shape stays at the exact center, running bottom to top, the same width, in every frame; it never shifts sideways, never grows or shrinks.
ONE PATH: the phone's blank screen becomes the lit avenue; the phone's thin metal edges become the lines of street lights along both sides of the avenue; the walnut desk's wood grain becomes the grid of dark streets and city blocks; the soft reflection on the glass becomes a river of headlights moving along the avenue.
NO THIRD OBJECT: nothing appears between the phone and the city; no other device, hand, person or object at any point.
NO FADE: one continuous physical transformation, every part visibly changing into its counterpart; never a crossfade or a double exposure.
LOOK: photoreal throughout, deep shadows, warm tungsten window lights, clean blacks, a faint cool haze over the city at the end; no glow bursts, no particles, no lens flare.
ACTION: 0-2s the phone lies still as the camera begins to rise; the edges of the phone begin to glint with tiny points of light. 2-4s the desk's wood grain darkens and sharpens into a street grid spreading outward from the phone; the phone's body flattens and its screen brightens into a glowing road. 4-6s buildings rise slightly from the grid as the camera keeps lifting; headlights start to move along the avenue, bottom to top.
Final frame: identical in composition to the last reference frame: the lit avenue at the exact center, running bottom to top, dark blocks with warm window lights on both sides, headlights moving.
AUDIO: a low, smooth rising whoosh that turns into a faint city hum; no music.
```

**Why it holds:** every part of the phone has a named destination, so the model has a path instead of a fade; the shared vertical shape is locked for position and width; first and last frames are inputs, so the prompt only has to describe the journey.
