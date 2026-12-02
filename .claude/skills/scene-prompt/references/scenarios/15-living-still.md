# 15. Living still (animating an illustration or photo)

**Use for:** turning an approved still into a 3 to 5 s clip that feels alive without redrawing it: story shorts made of 30 stills, listicle visuals, slide images turned into video, parallax "moving photos".

The goal is the opposite of most video prompts: **move as little of the subject as possible and keep the world breathing around it.** The still is the approved drawing; every big motion is a chance to go off-model.

## Block map

- **Using:** Format, Viewpoint (virtual: one slow push, pull or drift), Subject (`the exact image`), Locks (ON-MODEL, STYLE, COMPOSITION, NO TEXT), Action (camera + one small subject motion + background motion), End, Audio (usually none; sound is built later)
- **Skipping:** Space (the still carries it), Continuity, Look beyond "same style as the image" (repeating the look bible here can make the model repaint)

## Questions to answer

- Which way does the camera drift, and how far? Slow and short: about 5 to 10 percent of the frame.
- What one small thing does the subject do? Blink, breathe, a beard or cloak stirring, eyes shifting, a hand tightening. Nothing that turns the head far or opens the mouth wide.
- What in the background always moves? Torches flicker, smoke drifts, crowd sways, dogs' tails wag, water ripples, leaves fall, dust floats, stars twinkle.
- Does anything glint? One sparkle on gold, timed.

## Traps

The model redraws the face as it moves; flat ink turns into soft 3D shading; the camera move is too fast and the drawing stretches; lips flap as if talking; new characters appear in the background.

## Example

**Normal prompt:** `animate this shot of the old shepherd at the gate`

```text
Vertical 9:16, ONE single continuous take, 4 seconds, animating the reference image exactly as drawn. Virtual camera, ONE very slow continuous push-in toward the old man across the whole take, about 8 percent closer by the end; no cut, no rotation, no zoom jump.
ON-MODEL LOCK: the old man stays EXACTLY as drawn in the reference in every frame: the same huge head, small hooded eyes, white flowing beard, teal robe, patched charcoal cloak and crooked staff in his RIGHT hand; his face never redraws, never turns away, and his mouth stays as drawn.
STYLE LOCK: the same hand-inked storybook illustration in every frame: thin sepia ink lines, flat colour fills, one hard-edged shadow tone, aged-paper grain; never soft 3D shading, never photoreal, never smooth gradients.
COMPOSITION LOCK: the gate arch, the moon in the top RIGHT and the torches on the LEFT keep their positions; the lower-middle third stays calm for captions.
NO TEXT: no letters or numbers appear.
ACTION: 0-4s the camera pushes in slowly; the two torches on the LEFT flicker, their flame shapes changing every few frames and their warm light pulsing gently on his face; his beard and the hem of his cloak stir slightly in a night breeze; at 1.5s he blinks once, slowly; the five dogs at his feet wag their tails and one turns its head up toward him; a few dust specks drift through the torchlight.
Final frame: the same composition 8 percent closer, the old man as drawn, eyes open, torches mid-flicker, dogs looking up.
AUDIO: none.
```

**Why it holds:** the subject gets one tiny motion (a blink, a stir), everything else that moves is background; the style is locked against the 3D drift that image-to-video models default to; the push is small and slow so the drawing never stretches.

## Variations

| Shot | Motion recipe |
|---|---|
| Close-up reaction | Very slow push; eyes widen slightly or narrow; one blink; background barely moves |
| Wide crowd | Slow lateral drift; crowd sways and a few heads turn; banners or smoke move |
| Prop insert (coin, blade) | Slow push; one four-point sparkle travels across the gold at a set second; dust drifts |
| Landscape | Slow drift; clouds slide, water ripples, birds as small ink ticks crossing far away |
| Night | Torches flicker, the moon's glow pulses faintly, stars twinkle |
| Photo (realistic) | Gentle parallax push; hair and fabric stir; steam, light or leaves move; no facial expression change |
