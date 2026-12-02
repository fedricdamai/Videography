# Scene brief

One page, filled before any prompt. Rules: `../SKILL.md`.

## Gate

| Check | Answer |
|---|---|
| Subject is fictional, or a real person who gave written permission? | |
| Every person reads as an adult? | |
| Nothing here imitates a real event, brand or testimony? | |

## The scene

| Question | Answer |
|---|---|
| The scene in one sentence (who does what, where) | |
| Total length on screen (s) | |
| Aspect (16:9, 9:16, 1:1) | |
| Target model (Veo, Kling, Seedance, HeyGen, LTX, Muse, other) and its max take length | |
| Start from: a keyframe still / text only | |

## Camera

| Question | Answer |
|---|---|
| **Who holds the camera?** (POV character, tripod, gimbal operator, drone, CCTV) | |
| Distance to subject (arm's length, 2 m, across the room) | |
| The one move (static, gentle sway, slow push-in, orbit, pull-back) | |
| What of the camera holder may enter frame, and when | |
| What of the camera holder must never enter frame | |

## Space

| Question | Answer |
|---|---|
| Screen-LEFT | |
| Screen-RIGHT | |
| Behind the subject / depth | |
| **Anchor object** near the subject (picture frame, lamp, window) | |
| Where the subject stays the whole take | |

## Subject: the identity string

Five to eight features a model can lose. This exact text goes into every prompt.

| Feature | Value |
|---|---|
| Face origin and age range | |
| The one mark (mole, freckles, scar) and which side | |
| Hair (length, texture, color) | |
| Makeup or skin finish | |
| The one prop worn (glasses, earrings, cap) | |
| Outfit, layer 1 and layer 2 | |
| Body or build, if it matters to the shot | |

**Identity string:**

> the woman in the reference image, EXACT same person in every frame: ...

## Beats

One verb per beat. Two to four beats per 10 s.

| Seconds | Who | Verb | Detail | What enters or touches? |
|---|---|---|---|---|
| | | | | |

**Final frame** (framing, expression, every hand and prop):

## Drift risks → locks

| Risk | Lock name | Invariant, stated positively, with "in every frame" |
|---|---|---|
| Face changes or drifts in ethnicity | FACE LOCK | |
| Prop comes off or fades | ___ LOCK | |
| Camera holder appears | POV LOCK | |
| Subject walks off the mark | SPACE LOCK | |
| Contact breaks (hand leaves, chest vanishes) | PRESENCE LOCK | |
| Looks staged or CGI | REALISM LOCK | |

## Look and sound

| Question | Answer |
|---|---|
| Shot on (phone, cinema camera, CCTV, 16 mm) | |
| Light source you could point at (hallway sconce, window, monitor) | |
| Texture (soft focus, grain, compression, sharp) | |
| Speech: language, tone, the actual line | |
| Room tone and one sound effect, if any | |

## Seam plan

| Seg | Source | Seconds generated | Seconds used | What enters | What must survive the seam |
|---|---|---|---|---|---|
| 1 | keyframe | | 0 to | nothing new | |
| 2 | seam frame of seg 1 at __ s | | all | | |
