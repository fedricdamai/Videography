# Hands-only product demo

**What it is:** 15 to 30 s of hands using the product, shot close, no face. The product does its one trick on screen, captions say what's happening, the end card says where to get it.

**Why it works:** hands read as "a real person tried this" without needing a creator; the trick is the hook; close shots look expensive even on a phone.

**Best for:** physical products with a visible trick (it folds, it clicks, it pours, it lights up) and apps shown on a real phone screen.

## Real or generated?

**Film it if you can.** A real product in real hands is the most honest and usually the most convincing version, and it's legally simplest. Generated hands are fine for **mood and B-roll**, but a generated video of a product doing something must show what the real product really does. Never generate a product feature that doesn't exist.

For app demos, the phone screen is built in code (`/stageshow`), and the hands and phone can be filmed or generated with a blank screen (`../../scene-prompt/references/scenarios/13-text-and-ui.md`, SCREEN LOCK).

## Structure (20 s)

| Seconds | Shot | Caption |
|---|---|---|
| 0 to 2 | The trick, mid-action, closest shot | The hook: `it folds into your pocket` |
| 2 to 6 | Hands take it out of a bag or box | `this is [product]` |
| 6 to 12 | The trick again, slower, from a second angle | What's happening, in 3 to 5 words per group |
| 12 to 16 | One detail insert (texture, a button, a click) | The one spec that matters |
| 16 to 20 | Product on a surface, hands leave frame | End card: name, where to get it |

## Generated shots

Hands and products: **scenario 4** (product hero) with a HANDS lock, or **scenario 5** (macro). Lock the hands' look so cuts match:

```text
HANDS LOCK: the same pair of hands in every frame: an adult's hands, light-medium skin, short unpolished nails, a thin silver ring on the RIGHT ring finger, the cuff of an oatmeal knit sweater at each wrist; five fingers on each hand, natural joints; no face, arms above the forearm or other people ever enter the frame.
```

Seed every generated shot from a real photo of the product, never from text alone.

## Build

HyperFrames: cut on the action (each cut lands as the hand moves), captions per `hyperframes/references/captions.md` at 3 to 5 words per group, one click or snap sound effect per action, the real logo on the end card. Measure with `tools/flow_report.py`.

## Checklist

- [ ] The trick is in the first 2 seconds
- [ ] Every feature shown is real; product shots seeded from real photos
- [ ] Hands match across every shot
- [ ] App screens built in code, not generated
- [ ] Captions inside the safe band
