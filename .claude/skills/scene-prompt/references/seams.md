# Seams: one take, several generations

A model holds a person for a few seconds and then starts to average them out. So a long continuous take is built from short generations, each seeded from a frame of the last. The viewer sees one take. The seams are where it breaks, so they go where nothing can break.

## The rule

**Cut before anything new enters the frame, touches anything or transforms.**

Whatever enters after the seam is born and lives inside one generation, so it has no seam to vanish across. Whatever was in frame before the seam is carried by the seed pixels.

Good seam points:

- The beat before a hand, prop, second person or animal enters
- A held look, mouth closed or between words
- A pause at the top of a gesture, when the body is still
- The camera at rest between two moves
- No person in the shot: before the splash, before the light sweep starts, before the morph, while the forms drift slowly

Bad seam points:

- During contact (hand on neck, kiss, hug): the next generation re-solves the contact and the hand floats or vanishes
- Mid-gesture or mid-turn: motion blur in the seed turns into smear
- Mid-word: lips jump
- While a prop comes on or off: the model decides it was never there
- During a camera move: speed jumps at the seam
- Mid-morph or mid-splash: the in-between state can't be continued, only reinvented

## Picking the seed frame

The planned time is a target, not the answer. Pull every frame in a 0.5 s window around it and choose by eye:

```bash
mkdir -p assets/seam && ffmpeg -ss 3.9 -to 4.5 -i assets/s01.mp4 assets/seam/f_%03d.png
```

The best seed is the sharpest, stillest frame where every locked element is visible: for a person, face fully visible, eyes open, mouth closed or neutral, props on; for a product, every edge in focus; for a place, every landmark in frame. Save as PNG. JPEG or screenshot seeds lose skin detail and the next segment comes back softer.

If the frame you need is blurry everywhere, move the seam a beat earlier and plan the beat around a still moment.

## Using the seed

Part 2's prompt opens with the continuity block (anatomy block 2) and repeats the identity string word for word. The seed carries the pixels; the identity string carries the meaning the model needs to keep them.

Some models take a last frame too. When you need a seam to land on an exact pose, give Part 1 a last frame and Part 2 the same frame as its first.

## Joining

- **Never play the seed twice.** Part 1 ends one frame before the seed frame; Part 2 starts on its own first frame (the seed, re-rendered).
- **One grade across both.** Part 2 often comes back a touch brighter or cooler. Match it to Part 1 before any look grade.
- **One texture across both.** A single grain layer (photoreal) and, for held cameras, a single handheld wobble over the joined clip hide the micro-jump at the seam. Made looks get no grain unless the medium has it.
- **Audio straight across.** Room tone runs unbroken over the seam. A sound that cuts is heard before a picture that jumps is seen.
- **Check frame by frame.** Step across every seam in the exported MP4, not the preview. Look at the subject, every locked element and the anchor.

## How many seams

As few as the model's take length allows. A 14 s take on a 10 s model is two generations: about 4 s used from the first, 10 s from the second. Each extra seam is another roll of the face dice.
