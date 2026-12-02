---
name: scene-prompt
description: Turn a loose shot idea into a prompt pack for an AI video model (Veo, Kling, Seedance, HeyGen, LTX, Muse, Sora, Runway) specific enough to land on the first or second try. Covers every kind of generated shot - POV and handheld people, talking heads, two-person scenes, product heroes, macro and food, landscapes and establishing shots, action and vehicles, 3D and 2D animation, stop-motion and clay, abstract loops and motion graphics, morphs and match cuts - and routes text-only and UI shots to code instead. Produces a filled scene brief, the seam plan for multi-generation shots, one locked prompt per generation, and the frame-extraction and assembly steps. Use whenever someone wants to generate footage or animation with a video model, write or fix a text-to-video or image-to-video prompt, chain clips into one continuous take, keep a character, product or style consistent across clips, or asks why a generated clip drifted, lost a prop, changed a face, garbled text or cut badly.
---

# Scene prompt

A video model fills every gap you leave with its own average. The average face, the average light, the average camera, the average 3D style. Specific prompts are not long prompts. They are prompts with no gaps where it matters and no words where it doesn't.

Work in this order: **route, brief, seams, prompts, check, generate, join.** Never write a prompt before the brief is filled. A prompt written from a vibe drifts like a vibe.

If the shot belongs to a film, `/creative-director` decides the beat first; this skill takes over at the shot. References:

- `references/scenarios.md`: one playbook per kind of shot, with what must be in the prompt, the locks, the traps and a template
- `references/anatomy.md`: the ten blocks of a prompt and why each sits where it does
- `references/seams.md`: cutting one take into several generations
- `references/vocabulary.md`: viewpoints, moves, light, looks, verbs
- `references/failure-modes.md`: symptom, cause, fix
- `references/example-rooftop.md`: a full two-generation pack for a POV scene

## 0. Gate

- **People.** A real person's face, voice or body needs their written permission (CLAUDE.md). Without it, the subject is a generated, fictional person. Say so once, plainly, and move on.
- **Adults only.** Every person in a shot is written as an adult and reads as one. Romantic or intimate shots stay that way.
- **No deception.** No fake news footage, fake testimonials, real brands' products shown doing what they don't do, or a real brand's people saying what they didn't say.

## 1. Route: should a model make this at all?

Pick the scenario from `references/scenarios.md` first. Some shots are better built than generated:

| The shot is mostly... | Make it with | Why |
|---|---|---|
| Words on screen, titles, captions, stats | `/kinetic-type` in HyperFrames | Models misspell, and you can't art-direct a letter |
| Product UI, phone screens, dashboards, cursors | `/stageshow` | Models garble interfaces and invent buttons |
| Charts, maps, diagrams | `/hyperframes` (`/dataviz` rules) | Numbers must be true |
| Logos and brand marks | Real files, animated in HyperFrames | Models redraw logos wrong |
| A person, place, object, animal, material, or an animated style | **this skill** | That's what models are good at |

Hybrid is often best: generate a clean plate or a moving background with no text, then lay type, UI or logos on top in code.

## 2. Brief

Fill `templates/scene-brief.md` for the chosen scenario. Ask the person for what you can't infer; infer the rest and show it to them. Every brief answers:

1. **Scenario.** Which playbook in `references/scenarios.md`.
2. **Viewpoint.** What the camera is and how it moves. Four kinds: **held** (POV, selfie, operator, gimbal), **mounted** (tripod, slider, dolly, crane, drone, car mount, CCTV), **virtual** (an animation camera that can do impossible moves) or **flat** (no camera: a 2D plane). Only a held camera has a holder to name. Every kind gets exactly one move.
3. **Space.** Screen-left, screen-right, depth, and one anchor object, or for flat and abstract shots, the composition: what sits where on the canvas.
4. **Subject and its identity string.** The 5 to 8 features a model can lose, pasted word for word into every generation. A person, a character, a product, a vehicle, a place, a material or a style can all be the subject.
5. **Action.** Second by second, one verb per beat, 2 to 4 beats per 10 s.
6. **Locks.** Each drift risk becomes a named lock.
7. **Look.** Either a capture device and a light source (photoreal), or a named medium and its rules (animation, clay, 2D, abstract).
8. **Sound.** Speech, effects, room tone, or "no audio".

## 3. Seams

One generation is one continuous take of 4 to 10 s. Anything longer is several generations joined (`references/seams.md`):

- **Cut before anything new enters, touches or transforms.** A hand, a product, a second character, a morph, a splash. Never cut during contact, mid-gesture, mid-word, mid-morph or while a prop comes off. Whatever arrives after the seam lives in one generation and cannot vanish.
- **The seam frame is the seed.** Part 2 is generated from a still of Part 1 at the seam, chosen by eye: sharp, still, every locked element visible.
- **Fewer seams beat clever seams.**

Write the seam plan as a table: segment, source, seconds generated, seconds used, what enters, what must survive.

## 4. Prompts

One prompt per generation, in this order (`references/anatomy.md`). Not every block applies to every scenario; the scenario playbook says which are required.

| # | Block | Job |
|---|---|---|
| 1 | **Format** | Aspect, one take, duration |
| 2 | **Continuity** (Part 2+) | The seed is the previous moment; begin exactly on it |
| 3 | **Viewpoint** | Held, mounted, virtual or flat, plus the one move |
| 4 | **Space** | Left, right, depth, anchor; or canvas composition |
| 5 | **Subject** | The identity string, verbatim |
| 6 | **Locks** | One line per drift risk, stated as the invariant |
| 7 | **Look** | Device and light, or medium and its rules |
| 8 | **Action** | Timed beats, one verb each |
| 9 | **End state** | The last frame, described |
| 10 | **Audio** | Speech, effects, room, or none |

Rules that hold in every scenario:

- **Write the invariant, not the fear.** "Only his right hand enters from lower-left" beats "his face never appears". Naming what you don't want plants it. At most one short "never" per lock, after the positive line.
- **Say "in every frame".** Models hold a state for a few seconds and forget.
- **Caps for lock names and the one word that matters** (`LEFT`, `ON`, `ONE`). Nowhere else.
- **One move per take.** Two moves read as a cut.
- **Beats with seconds.** One verb per beat, verbs that paint.
- **Restate the end.** Long takes drift most at the end, and models drop the last clauses of long prompts first.
- **Image-to-video: move, don't repaint.** The seed carries the look; spend words on motion and locks.
- **Length.** As short as names every risk. Most single-take prompts land at 120 to 250 words (a working rule of thumb, not a published limit).

## 5. Check

- [ ] Routed: no text, UI, logo or chart left for the model to draw
- [ ] Brief filled for the scenario, gate passed
- [ ] Every generation is one take, 4 to 10 s, one move
- [ ] Every seam sits before an entrance, touch or transformation
- [ ] Space or composition is stated with an anchor
- [ ] Identity string is identical, word for word, in every prompt
- [ ] Every drift risk has a lock, positive, with "in every frame"
- [ ] Beats are timed, one verb each, and add up to the generated length
- [ ] Last beat describes the final frame
- [ ] Look names a device and light, or a medium and its rules, never both mixed
- [ ] No adjective stacks, no quality words ("8K", "masterpiece"), no jargon that fights the look

## 6. Generate

Through `/media-use` (HeyGen video, local LTX fallback), or hand the pack to the person for their own model:

```bash
npx hyperframes media-use generate --type video --first-frame assets/key.png --prompt "$(cat prompts/s01.txt)" --seconds 6 --aspect 16:9 --out assets/s01.mp4
```

Pick the seam frame by eye from a window around the plan:

```bash
mkdir -p assets/seam && ffmpeg -ss 3.9 -to 4.5 -i assets/s01.mp4 assets/seam/f_%03d.png
```

Generate again only for a fault you can name, once, with the fix from `references/failure-modes.md`.

## 7. Join

In HyperFrames: trim Part 1 to end one frame before the seed frame. One grade, one texture layer (grain for photoreal, none or the medium's own for animation) and, for held cameras, one handheld wobble across both parts. Room tone or the music bed runs straight across the seam. Add any type, UI or logos in code. Run `npx hyperframes lint` and `npx hyperframes check`, render, then step through the exported MP4 frame by frame across every seam.

## Output

Deliver, in this order: the route decision, the filled brief, the seam table, one fenced prompt per generation, the seed-frame instructions, and the join notes. Save it as `prompts/<shot>.md` inside the video's project folder (`examples/<project>/`). Keyframes, seed PNGs and generated clips are source footage: they stay out of git.
