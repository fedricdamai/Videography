---
name: scene-prompt
description: Turn a loose scene idea ("POV boyfriend in a hotel hallway", "founder walks into an empty office at dawn") into a prompt pack for an AI video model (Veo, Kling, Seedance, HeyGen, LTX, Muse, Sora, Runway) that is specific enough to land on the first or second try - a filled scene brief, the seam plan for multi-generation shots, one locked prompt per generation, and the frame-extraction and assembly steps. Use whenever someone wants to generate live-action or photoreal footage, write or fix a text-to-video or image-to-video prompt, chain clips into one continuous take, keep a character or prop consistent across clips, or asks why a generated clip drifted, lost a prop, changed a face or cut badly.
---

# Scene prompt

A video model fills every gap you leave with its own average. The average face, the average light, the average camera. Specific prompts are not long prompts. They are prompts with no gaps where it matters and no words where it doesn't.

Work in this order: **brief, seams, prompts, check, generate, join.** Never write a prompt before the brief is filled. A prompt written from a vibe drifts like a vibe.

If the scene belongs to a film, `/creative-director` decides the beat first; this skill takes over at the shot. Anatomy of a prompt: `references/anatomy.md`. Cutting one take into several generations: `references/seams.md`. Words that work: `references/vocabulary.md`. What went wrong and how to fix it: `references/failure-modes.md`. A full worked example: `references/example-rooftop.md`.

## 0. Gate

- **People.** A real person's face, voice or body needs their written permission (CLAUDE.md). Without it, the subject is a generated, fictional person. Say so once, plainly, and move on.
- **Adults only.** Every person in a scene is written as an adult and reads as one. Romantic or intimate scenes stay that way.
- **No deception.** No fake news footage, fake testimonials, or a real brand's people saying things they didn't say.

## 1. Brief

Fill `templates/scene-brief.md`. Ask the person for what you can't infer; infer the rest and show it to them. The brief answers seven questions:

1. **Who holds the camera, and where?** (a boyfriend at arm's length, a tripod on a desk, a drone at 40 m). This one choice sets framing, shake and what may enter frame.
2. **Where is everything, in screen terms?** Left, right, behind, the one fixed object beside the subject's head. Models keep space only when you hand them landmarks.
3. **Who is the subject, in 5 to 8 features a model can lose?** Face origin, the one mark (mole, freckles), hair, the one prop (glasses), the outfit in two layers. Write this once as the **identity string** and paste it word for word into every generation.
4. **What happens, second by second?** One verb per beat, 2 to 4 beats per 10 s.
5. **What must never change?** Each risk becomes a named lock (step 3).
6. **What does it look like it was shot on?** Device, light source, texture.
7. **What do we hear?** Language, tone, the actual line if the model makes audio, room tone.

## 2. Seams

One generation is one continuous take of 4 to 10 s. Anything longer is several generations joined. Plan the seams before writing a word (`references/seams.md`):

- **Cut before anything new enters or touches.** A hand, a prop, a second person, a kiss. Never cut during contact, mid-gesture, mid-word or while a prop comes off. Whatever enters after the seam lives in one generation and cannot vanish.
- **The seam frame is the seed.** Part 2 is generated from a still of Part 1 at the seam, chosen by eye: sharp, eyes open, mouth closed or neutral, every prop visible.
- **Fewer seams beat clever seams.** Each seam is one more chance for the face to drift.

Write the seam plan as a table: segment, source (keyframe or seam frame), seconds used, seconds generated, what enters, what must survive.

## 3. Prompts

One prompt per generation, built in this order (full anatomy and the reason for each block in `references/anatomy.md`):

| # | Block | Job | Example |
|---|---|---|---|
| 1 | **Format** | Aspect, one take, duration | `Landscape 16:9, ONE single continuous take, 8 seconds` |
| 2 | **Continuity** (Part 2+) | Tell it the seed is the previous moment | `CONTINUES seamlessly from the reference frame; begin exactly on it, no jump` |
| 3 | **Camera** | Who holds it, distance, the one move | `boyfriend-POV handheld phone at arm's length, one very slow push-in` |
| 4 | **Space** | Screen-left, screen-right, depth, the anchor object | `she leans on the wallpapered wall on the LEFT, a framed picture beside her head, dark door on the RIGHT` |
| 5 | **Subject** | The identity string, verbatim | `the woman in the reference image: ...` |
| 6 | **Locks** | One line per drift risk, stated as the invariant | `GLASSES LOCK: round rose-gold glasses ON in every frame` |
| 7 | **Realism** | Device, light, texture, what it is not | `real phone video, warm amber practical light, soft focus, natural skin, no studio light` |
| 8 | **Performance** | Timed beats, one verb each | `0-2.5s his right hand rises from lower-left and rests on the side of her neck` |
| 9 | **End state** | The last frame, described | `ends close on her face, smiling, his hand still at her neck` |
| 10 | **Audio** | Speech, tone, room | `she whispers in Indonesian; quiet hotel hum` |

Rules that matter most:

- **Write the invariant, not the fear.** "Only his right hand in a navy sleeve enters the frame" beats "his face never appears". Naming the thing you don't want plants it. Keep at most one "never" per lock, after the positive line.
- **Say "in every frame".** Models obey a state for a few seconds and forget. "In every frame" and "the whole video" are the cheapest drift insurance there is.
- **Caps for lock names and the one word that matters** (`LEFT`, `ON`, `ONE`). Nowhere else.
- **One camera move per take.** Push-in or sway or orbit. Two moves read as a cut.
- **Beats with seconds.** `0-2.5s ... 2.5-5s ...` beats prose. One verb per beat; pick verbs that paint (`leans`, `tucks`, `rests`) over verbs that summarise (`interacts`, `reacts`).
- **Restate the end.** Long takes drift most at the end. The last beat describes the final frame in full: framing, expression, where every hand and prop is.
- **Image-to-video: move, don't repaint.** The seed already carries the face and the room. Spend words on motion and on the locks, and keep the identity string short.
- **Length.** As short as names every risk. Most good single-take prompts land at 120 to 250 words; past 300 the model starts dropping clauses, usually the last ones, which is where your end state lives.

## 4. Check

Before generating, score the prompt against this list. Fix every no.

- [ ] Brief filled, gate passed, subject is fictional or permissioned and clearly adult
- [ ] Every generation is one take, 4 to 10 s, with one camera move
- [ ] Every seam sits before an entrance or a touch, never during one
- [ ] Space has screen-left, screen-right and one anchor object
- [ ] Identity string is identical, word for word, in every prompt
- [ ] Every drift risk named in the brief has a lock, phrased as the invariant, with "in every frame"
- [ ] Beats are timed, one verb each, and add up to the generated length
- [ ] Last beat describes the final frame
- [ ] Realism block names the device and the light source
- [ ] No adjective stacks ("stunning, beautiful, gorgeous"); no camera jargon the model ignores (lens mm for a phone POV)

## 5. Generate

Through `/media-use` (HeyGen video, local LTX fallback), or hand the pack to the person for their own model. With `/media-use`:

```bash
npx hyperframes media-use generate --type video --first-frame assets/key.png --prompt "$(cat prompts/s01.txt)" --seconds 6 --aspect 16:9 --out assets/s01.mp4
```

Pick the seam frame from the frames around the planned seam, by eye:

```bash
mkdir -p assets/seam && ffmpeg -ss 3.9 -to 4.5 -i assets/s01.mp4 assets/seam/f_%03d.png
```

Then generate Part 2 from that PNG (never a JPEG or a screenshot). Generate again only for a fault you can name (a prop vanished, the face changed, a cut inside the take), once, with the matching fix from `references/failure-modes.md`.

## 6. Join

In HyperFrames: trim Part 1 to end one frame before the seed frame, so no frame plays twice. One grade, one grain layer and one handheld wobble over both parts. Room tone runs straight across the seam. Run `npx hyperframes lint` and `npx hyperframes check`, render, then step through the exported MP4 frame by frame across every seam.

## Output

Deliver, in this order: the filled brief, the seam table, one fenced prompt per generation, the seed-frame instructions for every seam, and the join notes. Save it as `prompts/<scene>.md` inside the video's project folder (`examples/<project>/`) so the next take starts from it. Keyframes, seed PNGs and generated clips are source footage: they stay out of git.
