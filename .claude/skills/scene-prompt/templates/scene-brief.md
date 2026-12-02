# Scene brief

One page, filled before any prompt. Rules: `../SKILL.md`. How to expand: `../references/expansion.md`. Playbook and full example per kind of shot: `../references/scenarios/`. Skip rows that don't apply to the scenario; don't skip the scenario row.

## Route and gate

| Check | Answer |
|---|---|
| **Scenario** (1 to 13, a file in `references/scenarios/`) | |
| Anything here a model shouldn't draw? (text, UI, logo, chart: build those in code) | |
| People: fictional, or real with written permission? | |
| Every person reads as an adult? | |
| Nothing imitates a real event, brand, product claim or testimony? | |

## The shot

| Question | Answer |
|---|---|
| The shot in one sentence (what happens, where) | |
| Total length on screen (s) | |
| Aspect (16:9, 9:16, 1:1, 4:5) | |
| Target model and its max take length | |
| Start from: keyframe / product photo / character sheet / first and last frame / text only | |
| Will anything be laid on top later? (type, UI, logo: where on the canvas) | |

## Viewpoint

| Question | Answer |
|---|---|
| **Kind**: held / mounted / virtual / flat | |
| Held: who holds it, at what distance | |
| Mounted: which rig (tripod, slider, dolly, crane, drone, car mount, CCTV, motion-control), height and angle | |
| Virtual: the move, impossible ones allowed | |
| Flat: confirm "no camera move" | |
| **The one move** (static, sway, push-in, pull-back, orbit, track, tilt, rise, parallax) | |
| Framing at start and at end | |
| What of the holder may enter frame (held only) | |

## Space or composition

| Question | Answer |
|---|---|
| Screen-LEFT | |
| Screen-RIGHT | |
| Depth / background | |
| **Anchor** (object near the subject, landmark, or the surface it sits on) | |
| Where the subject stays | |
| Flat or abstract: where the motion lives, where the empty zone is | |

## Subject: the identity string

Five to eight features a model can lose. This exact text goes into every prompt. Fill the column for your subject.

| Person or character | Product or vehicle | Place | Material or abstract |
|---|---|---|---|
| Face origin, age range (adult) / proportions | Shape | Feature 1 + screen position | Material (viscosity, weave, glass, ink) |
| The one mark and its side / silhouette feature | Material and finish | Feature 2 + position | Color 1 |
| Hair / materials | Exact colors | Feature 3 + position | Color 2 |
| Skin or makeup / line style | Distinctive detail | Horizon, sky | Background |
| Worn prop | Scale against something known | Season, weather | Vessel or surface |
| Outfit, two layers / palette | | | |

**Identity string:**

> ...

## Action

One verb per beat. Two to four beats per 10 s. Actors can be people, light, weather, materials or the camera.

| Seconds | Actor | Verb | Detail | What enters, touches or transforms? |
|---|---|---|---|---|
| | | | | |

**Final frame** (framing, pose or state, every prop, light):

## Drift risks → locks

Keep the rows that apply. Write each invariant positively, with "in every frame".

| Risk | Lock | Invariant |
|---|---|---|
| Face or character changes | FACE / CHARACTER | |
| Worn prop fades or comes off | [PROP] | |
| Holder appears (held only) | POV | |
| Subject leaves its spot | SPACE | |
| Contact breaks | PRESENCE | |
| Two people swap sides or faces | SIDES | |
| Product redrawn | PRODUCT | |
| Garbled text or labels | NO TEXT | |
| Animation style drifts | STYLE | |
| Colors creep | PALETTE | |
| Landmarks melt | GEOGRAPHY | |
| Limbs or wheels break | ANATOMY / MECHANICS | |
| Liquids or cloth behave wrong | PHYSICS | |
| Motion invades the type zone | EMPTY ZONE | |
| Loop jumps | LOOP | |
| Looks staged, CGI or over-polished | REALISM / STYLE | |

## Look

| Question | Answer |
|---|---|
| **Family**: photoreal / made | |
| Photoreal: shot on (phone, cinema camera, product rig, drone, CCTV, 16 mm) | |
| Photoreal: light source you could point at | |
| Made: medium (stylized 3D, 2D cel, watercolor, clay, paper, abstract glass...) | |
| Made: line, fill, materials, frame-rate feel | |
| Palette | |
| Texture (grain, compression, jitter, paper, none) | |

## Sound

| Question | Answer |
|---|---|
| Speech: language, tone, the actual line | |
| Effects (one or two) | |
| Room tone or ambience | |
| Music: none / added later in HyperFrames | |

## Seam plan

| Seg | Source | Seconds generated | Seconds used | What enters, touches or transforms | What must survive the seam |
|---|---|---|---|---|---|
| 1 | keyframe | | 0 to | nothing new | |
| 2 | seam frame of seg 1 at __ s | | all | | |
