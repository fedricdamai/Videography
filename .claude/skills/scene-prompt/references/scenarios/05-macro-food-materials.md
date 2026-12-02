# 5. Macro, food and materials

**Use for:** pours, drips, splashes, sizzles, fabric, cosmetics textures, anything where the material is the star.

## Block map

- **Using:** Format, Viewpoint (mounted, very close), Space (surface + scale), Subject (the material and its vessel), Locks (PHYSICS, SCALE, VESSEL, NO HANDS or HANDS rule, NO TEXT), Look (photoreal macro), Action (the material's one event), End, Audio (optional foley)
- **Skipping:** FACE, POV, EYE LINE, SIDES. Space is small: a surface and a scale, not a room.

## Questions to answer

- The material: color, viscosity, translucency, how it moves (folds, beads, ribbons, splashes)?
- What does it land on or sit in? Exact shape and material.
- Scale: how many centimeters across does the frame show?
- Speed: real time or slow motion? Slow motion is kinder to physics.
- Are hands in shot? If not, lock them out. If yes, one hand, one action.

## Traps

Liquid moves like jelly or smoke; the scale jumps mid-take; food looks plastic; steam loops; a second pour appears from nowhere.

## Example

**Normal prompt:** `honey pouring on pancakes slow motion`

**Assumptions:** 16:9; no hands, the honey falls from above frame; three-stack of pancakes; slow-motion feel; foley allowed.

```text
Landscape 16:9, ONE single continuous take, 8 seconds, slow motion. Macro camera on a slider at the height of the top pancake, ONE very slow lateral glide from LEFT to RIGHT across the whole take, about 10 cm of travel; no zoom, no cut. A stack of three thick fluffy pancakes on a matte cream stoneware plate fills the center of the frame; the frame shows about 15 cm across; a small cube of pale butter sits slightly off-center on the top pancake, already softening; behind the plate, a warm wooden tabletop falls quickly out of focus into soft amber blur; nothing else is on the table.
SUBJECT LOCK: the same stack in every frame: three golden-brown pancakes with lacy, darker edges, each about 2 cm thick, slightly uneven, fluffy cross-section visible at the RIGHT where the stack is cut; the butter cube on top; the matte cream plate.
PHYSICS LOCK: the honey behaves like real thick honey in every frame: a single unbroken ribbon about as wide as a pencil falls from above the top edge of the frame, folds over itself in slow ribbons where it lands, spreads in a glossy pool, and creeps over the pancake edges in slow, heavy drips; it never splashes, never bounces, never moves like water or jelly.
SCALE LOCK: the stack stays the same size in the frame from the first frame to the last.
NO HANDS: no hands, spoons, jars or people ever enter the frame; the honey simply falls from above the top edge.
LOOK: food-commercial macro video, one warm soft key light from the back LEFT making the honey glow amber where it is thin, a faint white highlight running down the falling ribbon, tiny depth of field so only the top pancake and the honey are sharp, natural crumb texture, true golden color; no plastic sheen, no oversaturation, no CGI.
ACTION: 0-2.5s the honey ribbon falls into frame from the top center and lands just behind the butter cube, folding into a small coil. 2.5-5.5s the coil widens into a glossy pool that swallows the base of the butter, which slowly slides an inch to the RIGHT. 5.5-8s the honey reaches the front edge of the top pancake and the first heavy drip curls over and begins to crawl down the side; the ribbon from above thins to a thread and stops.
Final frame: the stack centered, a glossy amber pool on top with the half-melted butter cube sitting in it, one thick drip hanging from the front edge, the falling thread gone.
AUDIO: very soft sticky foley of the honey folding; a quiet room; no music.
```

**Why it holds:** the honey's behavior is written as physics, not adjectives; the ribbon's width gives scale; "no hands" stops the model adding a pourer; the slider moves only 10 cm so the macro scale can't jump.
