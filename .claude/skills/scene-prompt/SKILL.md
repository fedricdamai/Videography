---
name: scene-prompt
description: Expand a normal one-line video prompt into a locked, sample-density prompt for an AI video model (Veo, Kling, Seedance, Wan, HeyGen, LTX, Muse, Sora, Runway) - every noun pinned with visual modifiers and screen positions, every risk locked with its exception, every second of action timed - using only the blocks the scene needs, so a landscape gets no face lock and an abstract loop gets no camera holder. Fourteen scenarios with full before-and-after expansions (living stills, POV, calm talking head, creator "yapping" talking head with script and voice, two people, product, macro and food, landscape, action, 3D character, 2D and painterly, stop-motion, abstract loops, morphs) plus routing for text and UI, reusable {slot} templates for recurring AI-persona series, and the full AI-character and UGC-style brand video workflow (mood board, persona sheet, character still, talking video, edit) with testimonial rules. Also plans seams for multi-generation takes and the join. Use whenever someone wants to generate footage or animation with a video model, asks to make a prompt "more specific", "more detailed" or "like this one", wants to write or fix a text-to-video or image-to-video prompt, keep a character, product or style consistent, wants a character sheet, a still or keyframe, or to animate an illustration, wants to create an AI character, AI creator or AI UGC video (Arcads or similar), or asks why a generated clip drifted, lost a prop, changed a face or cut badly.
---

# Scene prompt

The person writes one line. The model needs every gap filled, or it fills them with its own average: the average face, the average light, the average camera, the average 3D style. This skill turns the one line into a prompt as dense as the two benchmarks the person shared: the hotel-hallway POV (choreographed: every second a timed beat) and the creator talking head (behavioral: a script sets the timing, the prompt sets behavior, voice and hard rules).

Dense means pinned, not padded. Every word is visual, positional, timed or a lock. And only the blocks the scene needs: a perfume bottle gets no FACE LOCK, a drone shot gets no camera holder, an abstract loop gets no room.

Work in this order: **gate, route, scenario, expand, seams, check, generate, join.**

References:

- `references/expansion.md`: **the core.** Block selection, the specificity ladder, the questions per block, the habits of both benchmark prompts, the density check
- `references/scenarios/`: one file per kind of shot, each with its block map, its questions, its traps, and a full before-and-after expansion at sample density
- `references/anatomy.md`: what each of the ten blocks and two closers does and why the order matters
- `references/seams.md`: splitting one take across generations
- `references/vocabulary.md`: viewpoints, moves, light, looks, verbs
- `references/failure-modes.md`: symptom, cause, fix
- `references/stills.md`: still-image prompts (keyframes, character turnaround sheets, scene stills edited from a sheet, slide photos) and the edit-don't-regenerate rule
- `references/character-and-ugc.md`: building a recurring AI character (mood board, persona sheet, character still, reference set) and the UGC-style brand video workflow, with the testimonial rules
- `references/reference-libraries.md`: free galleries of fictional AI faces (CC0), outfit-only images and mannequin poses (line art and depth) for character creation, with each site's rules and how to cite IDs

If the shot belongs to a film, `/creative-director` decides the beat first.

## 1. Gate

- **People.** A real person's face, voice or body needs their written permission (CLAUDE.md). Without it, the subject is a generated, fictional person. A photo found online (Pinterest, Instagram, stock with a face) is a real person: use it for mood, setting and wardrobe, never as the identity reference. Say so once and move on.
- **Adults only.** Every person reads as an adult. Romantic shots stay non-explicit.
- **No deception.** No fake news footage, fake testimonials, real brands' products or people shown doing what they don't do. Realistic AI people posted as real creators carry the platform's AI-generated label. In brand videos they are brand characters: they show, explain and react, and never claim time used, personal results, or to be a customer (FTC testimonial rule; `references/character-and-ugc.md`).

## 2. Route

Text, UI, logos and charts are built in code, not generated: `/kinetic-type`, `/stageshow`, `/hyperframes`. Models misspell and invent buttons. Generate the moving world; lay the words on top. See `scenarios/13-text-and-ui.md`.

## 3. Scenario

Pick one. Read its file before expanding; its example is the density target.

| # | File | Use for |
|---|---|---|
| 1 | `01-pov-handheld.md` | A person filmed by someone in the scene: boyfriend, friend, UGC |
| 2 | `02-talking-to-camera.md` | Calm presenter, founder, explainer: still hands, steady eye line |
| 3 | `03-two-people.md` | Dialogue, handoffs, couples, staff and customer |
| 4 | `04-product-hero.md` | A product turning, lit, revealed |
| 5 | `05-macro-food-materials.md` | Pours, drips, textures, cooking |
| 6 | `06-landscape-establishing.md` | Places, openers, time passing |
| 7 | `07-action-vehicles.md` | Sport, dance, cars, anything fast |
| 8 | `08-3d-character.md` | Mascots, stylized 3D worlds |
| 9 | `09-2d-painterly.md` | Cel, watercolor, ink, paper |
| 10 | `10-stop-motion-clay.md` | Handmade tabletop animation |
| 11 | `11-abstract-loop.md` | Backgrounds under type, brand loops |
| 12 | `12-morph-transition.md` | One thing becoming another |
| 13 | `13-text-and-ui.md` | Routed to code; in-world text when unavoidable |
| 14 | `14-creator-talking.md` (character first: `character-and-ugc.md`) | Creator "yapping" to their phone with a script: lively face and hands, voice, a reusable `{image1}` / `{script}` template for a series |
| 15 | `15-living-still.md` | Animating an approved still or illustration: small subject motion, background alive, stays on-model |

A shot that seems to be two scenarios is two shots. Cut between them.

## 4. Expand

Follow `references/expansion.md`, every time:

1. **Block map.** Write which blocks you use and which you skip, and why. A block that guards nothing is cut.
2. **Ladder.** Climb every vague word in the person's line to rung 5: category, kind, parts with visual modifiers, screen positions, duration and rule.
3. **Questions.** Answer the scenario's questions. What the person didn't say, choose and write down as an assumption.
4. **Pick the performance mode.** Choreographed (timed beats) for short action takes; behavioral (personality as visible behavior, driven by a script) when speech fills the take.
5. **Write** in the benchmarks' grammar: visual modifier on every noun, screen positions, durations on every state, "the camera IS / is NOT", locks with their exceptions, entrances with direction and description, key facts repeated in two or three blocks, beats as seconds + actor + verb + detail, look as what it is and what it isn't; for scripts, SCRIPT and VOICE & DELIVERY blocks; for long or busy prompts, REQUIREMENTS and INTENT closers.
6. **Density check** (end of `expansion.md`). Fix every miss.

Length follows density: the sample runs about 350 words per generation and holds, and the scenario examples run 310 to 460. Under 200 words, something is unpinned. Past about 500, models start dropping the end, so cut whatever isn't visual, positional, timed or a lock. (These ranges are working rules from the examples, not published limits.)

## 5. Seams

One generation is one take of 4 to 10 s (check the model). Longer takes are several generations (`references/seams.md`):

- **Cut before anything new enters, touches or transforms.** Never during contact, mid-gesture, mid-word, mid-morph.
- **The seam frame is the seed** for the next part, picked by eye, saved as PNG.
- **Part 2 opens with the continuity block** and repeats the identity string and locks word for word.

## 6. Check

- [ ] Gate passed; text, UI and logos routed to code
- [ ] Block map written; no block guards nothing; no needed block missing
- [ ] Every word of the person's line climbed to rung 4 or 5
- [ ] Every lock is positive, has "in every frame" or "the WHOLE video", and names its exception
- [ ] The most important locked element appears in two or three blocks, including the end
- [ ] Beats are timed, one verb each, every actor accounted for, adding up to the generated length
- [ ] One move per take; one look family per shot
- [ ] Scripts fit about 2.5 words per second and carry the word-for-word rules
- [ ] Output-level "no"s (captions, music, cuts, filters) sit in REQUIREMENTS; scene-level risks are positive locks
- [ ] Every seam before an entrance, touch or transformation
- [ ] Identity string and locks identical, word for word, across every part

## 7. Generate

Through `/media-use` (HeyGen video, local LTX fallback), or hand the pack to the person for their own model:

```bash
npx hyperframes media-use generate --type video --first-frame assets/key.png --prompt "$(cat prompts/s01.txt)" --seconds 6 --aspect 16:9 --out assets/s01.mp4
```

```bash
mkdir -p assets/seam && ffmpeg -ss 3.9 -to 4.5 -i assets/s01.mp4 assets/seam/f_%03d.png
```

Generate again only for a fault you can name, once, with the fix from `references/failure-modes.md`.

## 8. Join

In HyperFrames: trim Part 1 to end one frame before the seed frame. One grade across all parts; grain only for photoreal; handheld wobble only for held cameras. Sound runs straight across seams. Type, UI and logos go on in code. Run `npx hyperframes lint` and `npx hyperframes check`, render, and step through the exported MP4 frame by frame across every seam.

## Output

Deliver in this order:

1. **The person's line**, quoted
2. **Block map**: using, skipping, why
3. **Assumptions** you made where they didn't say
4. **Seam plan**, if more than one generation
5. **The prompt(s)**, one fenced block per generation, at sample density
6. **Seed-frame and join notes**

For a recurring series, also deliver the prompt as a template with `{slots}` for what changes per episode. For a new AI character, deliver the persona sheet, the character-still prompt and the three locked strings first (`references/character-and-ugc.md`).

Save it as `prompts/<shot>.md` inside the video's project folder (`examples/<project>/`). Keyframes, seed PNGs and generated clips are source footage and stay out of git. The brief template (`templates/scene-brief.md`) is for long shoots with many shots; for one shot, the block map and assumptions are enough.
