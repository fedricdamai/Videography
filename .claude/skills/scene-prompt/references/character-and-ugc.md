# AI characters and UGC-style videos

How to make a recurring AI creator who talks about a brand: from mood board to finished ad. Works with Arcads (character, then "Video + Talking AI"), any talking-video model, or this repo (`media-use generate --type image`, then `--type avatar` or `--type video`).

Five stages: **mood board → persona sheet → character image → talking video → edit.** Each stage hands the next a locked text, so the character stays the same person from the first video to the fiftieth.

## Two rules first

**1. Pinterest is for the mood, never the face.** A pin of a real person is that person's likeness. Uploading it as the character reference makes a deepfake of a stranger (CLAUDE.md: never use a real person's likeness without written permission), and most generation platforms forbid it too. Use pins for the setting, wardrobe, light, framing and vibe, and turn what you see into words. The face comes from a written description, so it belongs to nobody.

**2. The AI creator is a brand character, not a customer.** The FTC's rule on consumer reviews and testimonials (in force since October 2024) bans testimonials that misrepresent who is giving them, and names AI-generated fake reviews. An AI person saying "I've used this for three months and my skin cleared" is exactly that. Platforms also require realistic AI people to be labeled. So:

| The character may | The character may not |
|---|---|
| Show the product and how it works | Claim to have used it for any length of time |
| Explain features and what's in it | Report personal results ("it cleared my skin", "I lost 5 kg") |
| React to the product in the moment ("okay, this texture is wild") | Pose as an independent creator or a real customer |
| Hook, demo, compare, answer a common question | Do before-and-after or star-rating testimonials |
| Speak as the brand's own host or mascot | Run without the platform's AI-generated label |

Rewrite testimonial lines into demo lines:

| Testimonial (don't) | Brand character (do) |
|---|---|
| "I've been using this for a month and I'm obsessed." | "Okay, let me show you why everyone's talking about this." |
| "It totally fixed my sleep." | "It's got magnesium and nothing else. That's the whole label." |
| "Best purchase I made this year." | "Here's the part I didn't expect: it folds flat." |
| "My followers keep asking what I use." | "You asked how it works. Watch." |

## Stage 1: Mood board

Collect 6 to 12 pins: setting, wardrobe, light, framing, energy. Then translate every pin into words. The persona sheet takes words, not pictures.

| You see in the pin | You write |
|---|---|
| A cozy room with gray curtains | `floor-to-ceiling soft gray linen curtains behind her on the LEFT` |
| A warm glow | `warm amber LED strip along the top of dark walnut paneling, behind her on the RIGHT` |
| An oversized sweater look | `oversized oatmeal cable-knit sweater, sleeves half over her hands` |
| A casual sitting pose | `in a beige bouclé armchair, LEFT knee raised to her chest` |
| The "talking to my phone at night" feel | `iPhone front camera on a small tripod, slightly below eye level, dim cozy room` |

Skip the faces. If a pin's appeal *is* the face, describe the qualities (`open, friendly face, quick to smile`) and invent the features.

For a ready-made fictional face, outfit or pose, use the free reference galleries in `reference-libraries.md` (CC0 AI faces, outfit-only images, mannequin poses from five angles). Record each image's ID in the persona sheet.

## Stage 2: Persona sheet

The "detailed prompt to bring your character to life", written once and reused everywhere. Fill every row; every row ends up in a lock somewhere.

| Field | Example (fictional "Maya") |
|---|---|
| Internal name | Maya |
| Age (adult) | late 20s |
| Face | Filipina-Spanish, soft oval face, warm golden-tan skin with a natural satin finish, a few light freckles across her nose, dark brown almond eyes, full natural brows |
| The one mark | a small beauty mark above the RIGHT corner of her lips |
| Hair | dark brown, collarbone length, loose natural waves, center part |
| Build | slim, average height |
| Signature wardrobe | oversized knits in cream and oatmeal; thin gold hoops; one gold ring on her LEFT index finger |
| Home base | the beige bouclé armchair, gray curtains LEFT, walnut paneling with amber LED RIGHT |
| Camera habit | iPhone front camera on a tripod, slightly below eye level, medium-wide |
| Voice | late 20s, warm, slightly husky, neutral American accent, quick when excited |
| Behavior inventory | eyebrows lift on surprises; smiles break mid-sentence; glances to the upper LEFT when remembering; LEFT hand: pinch when precise, open palm when explaining, point at the lens on "you"; rests on her knee between gestures |
| Topics | what the brand's product does; quick how-tos; reactions to features |

From this, write three strings and never edit them again:

- **Identity string** (face, mark, hair, build, signature accessories)
- **Home-base string** (setting and camera habit)
- **Voice and behavior string**

## Stage 3: Character image

A still is not a video: no timing, no camera move, no script. Its blocks are **format, shot, subject, wardrobe, setting, light, expression and pose, look, requirements, intent** (`stills.md`). Same density rules as every prompt here, and the same rule after approval: every new image is an edit of the approved one, never a fresh prompt.

```text
Vertical 4:5 photo, a candid frame from an iPhone front-camera video, medium-wide seated shot from slightly below eye level, generous empty space above her head.
SUBJECT: a fictional woman in her late 20s, Filipina-Spanish, a soft oval face, warm golden-tan skin with a natural satin finish, a few light freckles across her nose, dark brown almond eyes, full natural brows, a small beauty mark above the RIGHT corner of her lips, dark brown collarbone-length hair in loose natural waves with a center part; slim, average height.
WARDROBE: an oversized oatmeal cable-knit sweater with the sleeves half over her hands, loose charcoal lounge trousers, thin gold hoop earrings, one thin gold ring on her LEFT index finger.
SETTING: she sits in a textured beige bouclé armchair angled slightly toward the camera, her LEFT knee raised to her chest; behind her on the LEFT, floor-to-ceiling soft gray linen curtains; behind her on the RIGHT, dark walnut wall paneling with a warm amber LED strip glowing along its top edge.
LIGHT: warm amber LED light from behind on the RIGHT, a soft lamp off-frame LEFT lighting her face, natural shadows, slightly dim and cozy.
EXPRESSION AND POSE: mid-sentence, mouth slightly open, eyebrows a little raised, a half smile, looking straight into the lens; her RIGHT hand holds a small white wired earphone mic just below her lips, its cable hanging across her sweater; her LEFT hand rests open on her raised knee.
LOOK: real iPhone front-camera frame at night: realistic skin texture with visible pores, subtle low-light noise, slight phone compression, true skin tones; no beauty filter, no skin smoothing, no studio light, no glamour retouching.
REQUIREMENTS: one person only; five fingers on each hand; no text, logos, watermarks or captions; no other people in reflections.
INTENT: a believable real-looking young woman caught mid-sentence in her own living room, not a model in a photoshoot.
```

Generate four. Pick one with this checklist: hands correct; eyes level and matching; the beauty mark on the RIGHT; no plastic skin; reads as a person, not a model. Then generate a **reference set** from the pick, with the pick as the reference image: the same woman front-on, at three-quarter, laughing, and in her second outfit. The set is what keeps her the same person across a series.

In this repo:

```bash
npx hyperframes media-use generate --type image --prompt "$(cat prompts/maya-still.txt)" --out assets/maya-01.png --plan
```

## Stage 4: Talking video

Pick the character image, then write the video prompt. In Arcads that's "Video + Talking AI"; elsewhere, a talking-video model or `media-use generate --type avatar --photo assets/maya-01.png`.

The video prompt is **scenario 14** (`scenarios/14-creator-talking.md`): paste the identity, home-base, voice and behavior strings into its template, set `{image1}` to the chosen still, and write the script under the brand-character rules above. Because the still already carries the face and room, the prompt spends its words on performance, voice, the script rules and the locks.

Script for a 15 s brand-character video, about 35 words:

```text
Okay, you asked how this thing actually works. Watch. It clips on here... and that's it. No app, no setup. Honestly? I didn't think it'd be that easy. Link's right there.
```

Every line shows or reacts. None claims time used or results.

## Stage 5: Edit

The generated clip is raw footage. The ad is built in HyperFrames:

- **Hook text** in the first second (`/kinetic-type`), not generated
- **Captions** in code, styled to the brand, inside the platform's safe zone
- **Product B-roll** from scenarios 4 or 5, cut in on the nouns the script says
- **End card** with the CTA and the real logo
- **The AI-generated label**, where the platform puts it, plus a small on-screen note if the brand wants one
- **Measure** with `tools/flow_report.py` like every other draft

## Keeping a series consistent

Locked across every episode: identity string, home base, voice, behavior inventory, the reference set. Changes per episode: the script, one outfit from the approved set, the hook. Change the face or room only by making a new character.
