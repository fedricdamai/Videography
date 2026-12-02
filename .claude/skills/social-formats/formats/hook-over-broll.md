# Hook over B-roll

**What it is:** one 5 to 9 s atmospheric clip, one line of text on top, and a trending or original sound. `POV: you finally put your phone in another room` over a slow shot of rain on a window and a mug of tea. It loops, so people watch it twice.

**Why it works:** the line does the work; the clip sets the mood in a quarter second; it's so short that the loop doubles the watch time; it costs almost nothing, so you can post a lot of hooks.

**Best for:** relatable feelings an app or product solves (calm, focus, cosy, freedom, nostalgia), and for testing hooks cheaply before spending on bigger formats.

## Structure

| Seconds | What |
|---|---|
| 0.0 to 0.3 | Clip already moving; text appears by 0.2 s at the latest |
| 0.3 to end | Text holds; one slow camera move or one small action in the clip |
| Last 0.5 s | Clip ends on a frame that cuts cleanly back to its first frame |

Text: one line, under 8 words where possible, top of the safe band, lowercase. Optional second line in the caption, not on screen.

## The clip

Generate it with `/scene-prompt`: usually **scenario 6** (landscape), **5** (macro) or **11** (abstract loop) with an **EMPTY ZONE** at the top for the text and a **LOOP** lock. No people needed, which removes most risks. Template:

```text
Vertical 9:16, ONE single continuous take, 7 seconds, a seamless loop. Tripod, locked off, a slow continuous push-in barely noticeable across the whole take; no cut. [SCENE with screen positions, e.g. a rain-streaked window fills the frame; on the sill at the bottom RIGHT, a white ceramic mug of tea with a thin curl of steam; outside, a blurred grey-green garden; the top third of the frame is soft, out-of-focus window and rain only.]
EMPTY ZONE LOCK: the top third of the frame stays soft, calm and free of objects in every frame.
LOOP LOCK: the last frame matches the first frame; rain and steam move continuously without a jump.
NO TEXT, NO PEOPLE: no letters, logos, hands or people in any frame.
LOOK: real phone video on a rainy afternoon, soft overcast light from outside, muted greens and greys, slight grain, gentle focus falloff; no oversaturation, no CGI.
ACTION: 0-7s raindrops gather and run down the glass in slow, uneven trails; the steam curls up and drifts to the LEFT.
Final frame: identical in composition to the first frame.
AUDIO: none.
```

## Build

HyperFrames: the clip full-frame, one text layer from `/kinetic-type` (a soft fade or a type-on, nothing loud), then `npx hyperframes lint`, `check`, render. Add sound in the app when posting if it's a platform-library sound; never bake a commercial track into the export.

## Making it a machine

One clip can carry ten hooks. Generate 5 clips per mood, write 50 hooks, post each clip with a different hook, and log which hooks travel (`../references/testing.md`). Winning hooks graduate to slideshows or story shorts.

## Checklist

- [ ] Text visible by 0.2 s, inside the safe band, under 8 words
- [ ] Clip loops without a jump
- [ ] No people, text or logos in the generated clip
- [ ] Sound licensed or added in-app
