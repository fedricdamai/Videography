# 8. 3D animated character

**Use for:** mascots, explainer characters, stylized brand worlds.

## Block map

- **Using:** Format, Viewpoint (virtual), Space (the set), Subject (character: proportions, materials, colors, silhouette feature), Locks (CHARACTER, STYLE, PALETTE, ANATOMY count, SPACE), Look (made: medium and its rules), Action (key poses), End, Audio (optional)
- **Skipping:** REALISM (wrong family: photoreal words pull a made look toward uncanny), FACE as a person lock (use CHARACTER), POV.

## Questions to answer

- Proportions as ratios: head to body, limb thickness.
- Materials: matte clay-like, felt, glossy vinyl, brushed metal.
- Exact colors and where each sits.
- The silhouette feature you'd recognize in shadow.
- The set: 3 to 5 props with positions; how simplified.
- Key poses per beat, not continuous description.
- Seed: a character sheet or one approved still in exactly this style.

## Traps

Drifts toward a generic big-studio look; proportions creep (the head shrinks); extra fingers; materials turn semi-realistic; the set rearranges.

## Example

**Normal prompt:** `cute robot mascot waving hello in a kitchen`

**Assumptions:** seeded from an approved character still; 1:1 for social; a 3D style with matte, toy-like materials; one camera move; a short sound effect, music later.

```text
Square 1:1, ONE single continuous take, 6 seconds. Virtual camera at the robot's eye height, ONE slow continuous push-in from a medium shot to a medium close-up across the whole take; no cut, no orbit. A simplified stylized kitchen: a pale mint-green counter runs along the back; on the LEFT end of the counter, a round cream-colored kettle; on the RIGHT end, three stacked terracotta bowls; above the counter, a round window with a soft yellow morning sky; the floor is warm light-oak planks. The robot stands on the floor at the center, in front of the counter, the WHOLE video; it never walks away.
CHARACTER LOCK: the robot in the reference image, EXACT same character in every frame: a rounded capsule-shaped body in matte coral-orange, a separate dome head in matte cream about half the size of its body, a dark navy glass visor across the face with two round white LED eyes, short stubby navy arms with three rounded fingers on each hand, two short navy legs with round feet, ONE thin antenna on top of its head with a small yellow ball that bends slightly to the LEFT; its proportions, colors and parts never change.
ANATOMY LOCK: two arms, three fingers on each hand, two legs, one antenna, in every frame.
STYLE LOCK: stylized 3D animation in every frame: soft rounded shapes, matte toy-like materials with a faint satin sheen, soft global illumination, gentle ambient occlusion in the corners, no outlines; never photoreal, never glossy plastic, never 2D.
PALETTE LOCK: only coral-orange, cream, navy, mint green, warm oak, terracotta and soft yellow in every frame.
LOOK: warm morning light from the round window behind the robot, a soft rim on its head and shoulders, a soft fill from the front LEFT, gentle depth of field softening the counter, animated at a smooth 24 frames per second with slight squash and stretch.
ACTION: 0-1.5s the robot stands still facing the camera, LED eyes as two round dots; its antenna ball wobbles once. 1.5-3s it notices the camera: the LED eyes widen, then curve into happy upside-down crescents; it does a tiny bounce on its feet. 3-5s it raises its RIGHT arm high and waves three times, side to side, its whole body tilting with each wave, antenna ball swinging the opposite way. 5-6s it lowers the arm and tilts its head slightly to the LEFT, eyes still smiling.
Final frame: medium close-up, the robot centered, head tilted LEFT, eyes as happy crescents, antenna bent LEFT with its yellow ball, kettle soft on the LEFT, bowls soft on the RIGHT.
AUDIO: a soft, cheerful two-note electronic chirp at 1.5s and a tiny servo whir on each wave; no music, no speech.
```

**Why it holds:** the style is described by its rules (materials, light, outlines, frame rate) instead of a studio's name; fingers and antenna are counted; the palette is closed; poses are keyed by second, which is how animation reads.
