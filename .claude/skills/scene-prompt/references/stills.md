# Stills: keyframes, character sheets, slides

A still feeds almost everything: the first frame of a video, the identity reference for a character, the slides of a carousel, the 30 pictures of a story short. Same density rules as video prompts, different blocks, and one rule that matters more than any other.

## The rule: edit, don't regenerate

A fresh text prompt redraws the character from scratch every time, and the face drifts. Once a character, product or place is approved, **every new still is an edit of the approved image**, with the approved image as the reference: "place this exact character into...". The reference carries the pixels; the prompt carries only what changes.

Order of authority:

1. **Character sheet** (one per character, approved once)
2. **Scene stills** edited from the sheet
3. **Video** animated from the stills (first frame)

Never skip a level. A video generated from text alone has no anchor.

## Still blocks

No timing, no camera move, no script. In this order:

| # | Block | Job |
|---|---|---|
| 1 | **Format** | Aspect and what kind of image: `vertical 9:16 photo, an unposed iPhone snapshot` / `character turnaround sheet` / `storybook illustration` |
| 2 | **Shot** | Framing, angle, where the subject sits, where the empty space is (for text or captions) |
| 3 | **Subject** | The identity string, or for edits: `this exact character from the reference` + what must stay |
| 4 | **Wardrobe and props** | Each with a visual modifier and a side |
| 5 | **Setting** | LEFT, RIGHT, behind, the anchor |
| 6 | **Light** | Source and direction; or the look bible's light rule |
| 7 | **Expression and pose** | One moment, as if paused mid-action |
| 8 | **Look** | Photoreal device and texture, or the look bible pasted word for word |
| 9 | **Requirements** | Count of people, hands, no text, empty zones |
| 10 | **Intent** | What it must feel like, in one sentence |

## Character sheet (turnaround + expressions)

The source of truth for a character. Plain background, nothing else.

```text
Character turnaround sheet on a plain [warm parchment / light grey] background, one character shown four times in a row at the same size and scale, evenly spaced, left to right: FRONT view, SIDE view facing RIGHT, BACK view, three-quarter view; below them, a row of four head close-ups with expressions: NEUTRAL, ANGRY, SHOCKED, CALM.
CHARACTER: [identity string: age (adult), build, head and face, the one mark and its side, hair, clothing in two layers with colours, the prop and which hand].
[LOOK: the look bible, or a photoreal look for a realistic persona]
REQUIREMENTS: the same character in all eight drawings, identical proportions, clothing and props; no text, labels or names; no background scene.
INTENT: a clean model sheet someone could draw or render this character from in any shot.
```

For photoreal personas, replace the turnaround with a **reference set**: the same person front-on, three-quarter, laughing, and in a second outfit, each edited from the first approved photo (`character-and-ugc.md`).

## Scene still, edited from the sheet

```text
Using the reference character sheet, place this exact character, [name], into a new scene. Keep [his/her] face, [hair/beard], clothing, props and proportions EXACTLY as on the sheet, in the same style.
SHOT: vertical 9:16, [framing and angle]; [where the character stands, facing which way]; [the expression from the sheet: SHOCKED / CALM ...].
SCENE: [LEFT], [RIGHT], [behind], [anchor]; [what else is in frame, from which sheet].
[LOOK and PALETTE pasted word for word]
REQUIREMENTS: [exact count of characters]; no text; empty, calm space in the [lower-middle third] for captions.
```

Two characters in one still: give each a sheet, pass both as references, and tie each to a side (`[name A] on the LEFT, [name B] on the RIGHT`).

## Shot variety from one sheet

A story needs close-ups, wides and inserts. Cycle through these so no two neighbours match:

| Shot | Use for |
|---|---|
| Extreme close-up (eyes or mouth) | The reaction, the decision |
| Close-up (head and shoulders) | Who's speaking or feeling |
| Medium (waist up) | Action with hands, two people talking |
| Wide (full figure in the place) | Arrivals, where we are |
| Crowd or establishing | Scale, the world reacting |
| Prop insert (a coin, a key, a blade, a letter) | The detail the story turns on |
| Over-the-shoulder | Confrontation, discovery |
| Low angle | Power, threat |
| High angle | Smallness, defeat |

## Slide photos

For carousels: the subject in the lower two thirds, a calm plain area in the top third for the hook, no text in the image (`social-formats/formats/slideshow-carousel.md` has the full prompt).

## Checking a still

- Face or character matches the sheet (compare side by side)
- Hands: five fingers, natural joints
- The one mark on the correct side; the prop in the correct hand
- Empty zone empty
- No text, watermark or stray letters
- Contact sheet of the whole set looks like one world:

```bash
ffmpeg -i "assets/s%02d.png" -vf "scale=270:-1,tile=6x6" -frames:v 1 assets/contact.png
```
