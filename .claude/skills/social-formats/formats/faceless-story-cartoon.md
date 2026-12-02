# Storybook-cartoon story short

**What it is:** a 60 to 90 s vertical short that tells one strange true story, legend or myth in the look of an old hand-inked picture book. A narrator's voice, a new still every 2 to 3 seconds, each still gently animated, big yellow word-by-word captions. Faceless: no presenter, no real people.

**Why it works:** the first line drops you into the strangest moment; the hand-made look reads as "a story", not "an ad"; a new picture every 2 to 3 s keeps the eye fed; one punchline at the end makes people share it.

**Best for:** history, legends, myths, folklore, weird true events, the origin of a word or a custom. A whole channel can run on one look and one voice.

This file adapts a shared "animation director" prompt into this repo's tools, with a few gaps filled: an approval gate after each step, a look bible you write once, edit-don't-regenerate for every still, and an honest review at the end.

## Gates: stop for an OK after each

1. **Story.** The person gives a story, or a topic and you pitch 5. Also: length (60 to 90 s, or a 10 s test first) and voice (their recording, or a HeyGen voice via `/media-use`).
2. **Script + 3 titles.**
3. **Look bible** (first story only; reused after).
4. **Character sheets.**
5. **Shot list.**
6. **Stills** (show a contact sheet).
7. **Animated shots.**
8. **Build and review.**

Never run two gates without the OK in between. Each step is cheap to change and expensive to change later.

## 1. Pitch

Five ideas, each as: the strangest moment in one line, the punchline in one line, and how sure the facts are (`documented`, `mostly documented`, `legend`). Pick stories with **one wild image** (`an old man walks into a besieged city with forty dogs`) and **one turn**.

## 2. Script

- **Open on the strangest moment.** Not "In 1453...". `Forty dogs walked through the city gate. Behind them, one old man.`
- **Then rewind fast,** one line of context, and run the story in order.
- **End on one short punchline.** Six words or fewer.
- **About 3.5 words per second.** Narration isn't lip-synced, so it can run faster than talking heads: 60 s holds about 210 words, 90 s about 315.
- **Short sentences.** Every sentence is roughly one shot.
- **Flag every fact you couldn't verify** inline as `[unverified]`, say `legend has it` for legends, and list sources under the script.
- **3 titles,** each a hook structure from `../references/hooks.md`, under 8 words.

## 3. Look bible (written once, pasted everywhere)

Describe technique, never another channel's characters. An example look in the spirit of the shared prompt:

```text
LOOK: an old hand-inked storybook illustration: thin sepia ink outlines of slightly uneven weight; flat colour fills with no gradients; ONE hard-edged shadow tone per colour, cut in a clean shape, never soft; subtle aged-paper grain across the whole frame.
PALETTE: deep cobalt-blue night, pink-salmon skin, teal robes, warm parchment, charcoal, and ONE gold accent; no other colours.
CHARACTER DESIGN: big heavy heads on smaller bodies, small hooded eyes, deep ink wrinkles, oversized beards and moustaches drawn as flowing ink shapes; every member of the cast exaggerated the same way, never as a marker of ethnicity or religion.
NIGHT: a pale flat moon, torches with simple flame shapes, warm orange light on faces, cool blue shadows.
SPARKLE: gold coins, crowns and blades get one small four-point sparkle each.
```

Write your own look per channel with the same five headings (look, palette, character design, night or light rule, accent rule). Two more starting points: **two-colour linocut** (black ink and one red, carved-line texture, paper white as the third colour) and **gouache picture book** (opaque matte paint, soft brush edges, muted earth palette, painted paper texture).

## 4. Character sheets

One sheet per lead, made once per story, the source for every still.

```text
Character turnaround sheet on a plain warm parchment background, one character shown four times in a row at the same size and scale, evenly spaced, left to right: FRONT view, SIDE view facing RIGHT, BACK view, three-quarter view; below them, a row of four head close-ups with expressions: NEUTRAL, ANGRY, SHOCKED, CALM.
CHARACTER: [name], an old shepherd in his seventies: a huge heavy head with a domed bald crown, small hooded eyes under thick white brows, deep ink wrinkles across the forehead and cheeks, a long white beard reaching his belt drawn as flowing ink waves, a big hooked nose; a lean body slightly stooped; a faded teal wool robe tied with a rope belt, a patched charcoal cloak, bare sandaled feet; a tall crooked wooden staff in his RIGHT hand in every view.
[LOOK and PALETTE from the look bible, pasted word for word]
REQUIREMENTS: the same character in all eight drawings, identical proportions, robe, beard and staff; no text, labels or names on the sheet; no background scene.
INTENT: a clean model sheet an animator could draw this character from in any shot.
```

Animals and props that recur get their own small sheet (`a pack of scruffy mixed-breed dogs, five designs, front and side`).

## 5. Shot list

One still per shot, a new shot every 2 to 3 seconds, matched to the script sentence it covers:

| # | Seconds | Line | Framing | Who and what | Background motion |
|---|---|---|---|---|---|
| 1 | 0.0 to 2.5 | "Forty dogs walked through the city gate." | wide, low angle | the dog pack pouring through a huge arched gate at night | torches flicker, dust |
| 2 | 2.5 to 5.0 | "Behind them, one old man." | medium | the shepherd stepping through, staff raised | dogs' tails wag, cloak stirs |
| 3 | 5.0 to 7.0 | "The guards didn't move." | close-up | a guard's shocked face, eyes wide | torchlight flickers on his face |

Rules: mix **close-ups, wide crowd shots and prop inserts** (a coin, a key, a blade); **never the same framing twice in a row**; every shot names one thing that will move in the background.

## 6. Stills: edit the sheet, never re-prompt from scratch

Every still is made by **editing the character sheet into the scene**, with the sheet as the reference image. A fresh text prompt redraws the face; an edit keeps it.

```text
Using the reference character sheet, place this exact character, [name], into a new scene. Keep his face, beard, robe, staff and proportions EXACTLY as on the sheet, in the same ink and colour style.
SHOT: vertical 9:16, a medium shot from slightly below; he stands in a huge stone gate arch at night, staff raised in his RIGHT hand, mouth open mid-shout, SHOCKED expression from the sheet.
SCENE: behind him, a dark cobblestone street; on the LEFT, two torches in iron brackets on the wall; at his feet, five scruffy dogs from the dog sheet looking up at him; a pale flat moon in the top RIGHT; empty, calm space in the lower-middle third for captions.
[LOOK and PALETTE from the look bible, pasted word for word]
REQUIREMENTS: one old man only; no text; nothing important in the lower-middle third.
```

In this repo: `npx hyperframes media-use generate --type image --reference assets/sheet-shepherd.png --prompt "$(cat prompts/s02.txt)" --out assets/s02.png`. In Higgsfield: the image-edit model (the shared prompt uses Nano Banana) with the sheet as input.

Show the person a contact sheet of all stills before animating:

```bash
ffmpeg -i "assets/s%02d.png" -vf "scale=270:-1,tile=6x6" -frames:v 1 assets/contact.png
```

## 7. Animate each still

Each still becomes a 3 to 5 s clip: **scenario 15, the living still** (`scene-prompt/references/scenarios/15-living-still.md`). One slow push or drift; something always moving in the background (torches, crowd, animals, smoke, cloth); the character's face moves little, so it stays on-model.

In this repo: `npx hyperframes media-use generate --type video --first-frame assets/s02.png --prompt "$(cat prompts/s02-move.txt)" --seconds 4 --out assets/s02.mp4`. In Higgsfield: the image-to-video model (the shared prompt uses Seedance 2.0).

## 8. Build in HyperFrames

1. **Voiceover first.** Record, or generate with `/media-use`. Then time every word: `npx hyperframes transcribe assets/vo.mp3 --json` (`hyperframes/references/captions.md`).
2. **Cut on the real silences.** Each shot starts at the first word of its sentence and ends at the next sentence's first word; trim each clip to fit.
3. **Captions:** yellow, rounded heavy type, 1 to 3 words per group, lower middle of the safe band, never over a face; one group visible at a time, timed to the words.
4. **Sound:** VO on top; a quiet bed (licensed or original) ducked under it; one sound effect per big moment (gate creak, dogs barking), not more.
5. `npx hyperframes lint`, `npx hyperframes check`, render, **watch the MP4.**

## 9. Honest review

After watching the export, tell the person plainly what came out weaker than planned: shots where a face drifted off-model, motion that looks rubbery, captions that cover something, a fact still unverified, a punchline that lands late. Offer the one fix per problem.

## Checklist

- [ ] Original cast; no living people; no other channel's characters
- [ ] Opens on the strangest moment; ends on a punchline of six words or fewer
- [ ] About 3.5 words per second; unverified facts flagged; sources listed
- [ ] Look bible pasted word for word into every sheet and still prompt
- [ ] Every still edited from its sheet; contact sheet approved
- [ ] No two shots in a row with the same framing; every shot has background motion
- [ ] Captions 1 to 3 words, inside the safe band, clear of faces
- [ ] Watched the exported MP4 and reported the weak spots
