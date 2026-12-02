# Anatomy of a scene prompt

Ten core blocks, always in this order, plus two closers. Not every scenario uses all of them: a landscape has no performance lock, an abstract loop has no space in the room sense, a flat 2D shot has no camera move. Each file in `scenarios/` opens with the block map for that kind of shot; `expansion.md` says how to choose. The examples below come from a POV shot because it uses all ten; each block notes how it changes for other scenarios.

The order matters. Models weight the start of a prompt most and drop clauses from the end first, so the things that set the whole frame come first and the things that only matter late come last, restated where they matter.

Grounding: Google's Veo guide builds prompts from cinematography, subject, action, context and style, and says image-to-video prompts should spend their words on movement because the image already carries subject, scene and style. Third-party Kling and Seedance guides agree on first-frame pinning, last-frame chaining and restating the end state. Model names and limits move fast: check the model's current docs before relying on a number.

## 1. Format

`Landscape 16:9, ONE single continuous take, 8 seconds.`

Aspect first, because it sets every composition decision after it. "ONE single continuous take" stops the model from inventing a cut, which many models do on their own past 5 s.

## 2. Continuity (every segment after the first)

`ONE single continuous take that CONTINUES seamlessly from the reference photo - the reference is the exact previous moment of this same scene: same spot, same wall on the LEFT, same warm light; begin EXACTLY from that frame and flow on without any jump or cut.`

Without this, the model treats the seed as a style reference and re-stages the scene. Repeat the two or three space anchors here, short.

## 3. Viewpoint

What the camera is, where it is, and its one move. Four kinds:

| Kind | Example | Say |
|---|---|---|
| **Held** | POV, selfie, operator, gimbal | The holder, the distance, the move. `The camera IS the boyfriend at arm's length, ONE very slow push-in` |
| **Mounted** | Tripod, slider, dolly, crane, drone, car mount, CCTV, motion-control | The rig, the height or angle, the move. `Motion-control rig, one slow 60-degree orbit LEFT, constant speed` |
| **Virtual** | Any animated shot | The move, even an impossible one. `The camera glides forward through the keyhole into the room` |
| **Flat** | 2D drawing, abstract plane | That there is no camera. `A flat 2D frame, no camera move; only the drawing animates` |

A holder explains shake and framing better than any shake adjective, so name one when the camera is held, and "The camera IS X" stops selfie framing. When the camera is mounted, the rig does the same job: "drone at 60 m" carries height, steadiness and drift in four words. When there is no camera, say so, or the model adds a slow zoom by habit.

## 4. Space or composition

Live action and 3D: `She leans with her back against the wallpapered wall on the LEFT side of the frame, a framed picture hanging right beside her head; a dark wooden door and warm corridor depth to the RIGHT. She stays in this spot the WHOLE video.`

Screen-left, screen-right, depth, and one anchor object near the subject. The anchor is the trick: a fixed point for the model to keep relative position against, and for you to check drift against. Add where the subject stays, or the model will walk her down the corridor. For a landscape the anchors are geography (`the river curves from lower-LEFT to upper-RIGHT, the church on the RIGHT bank`). For a product, the surface and the empty background.

Flat and abstract: describe the canvas instead. `Motion concentrated in the RIGHT third; the LEFT two thirds stay calm and dark.` When type goes on top later, the empty zone is the most important line in the prompt.

## 5. Subject: the identity string

The subject is whatever the viewer must recognize from start to finish: a person, a character, a product, a vehicle, a place, a material, or a style itself. The rule is the same for all of them. The person example:

`SUBJECT LOCK: the woman in the reference image - EXACT same person in every frame: identical Indonesian face, dewy skin with pink blush, glossy coral-pink lips, freckles, small mole on her LEFT cheek, wavy bob with balayage, round rose-gold glasses ON, beige camisole under an open cream knit cardigan, tiny pendant necklace.`

Five to eight features, ordered face first, then the mark, hair, prop, outfit. Choose features the model can lose: a mole flips sides, glasses come off, balayage turns solid, a face origin drifts toward the training average. Skip features it can't lose (two eyes). Paste the identical string into every segment. Changing one word between segments invites the model to change the person.

With a keyframe, keep it to the features that drift. Without one, it carries the whole look and can run longer.

What the identity string carries for other subjects:

| Subject | Carry |
|---|---|
| Product | Shape, material and finish, exact colors, the one distinctive detail, scale against something known |
| 3D or 2D character | Proportions, materials or line style, exact colors, the silhouette feature |
| Vehicle | Body shape, color, wheel count, one detail; never a real make's badge |
| Place | 4 to 6 fixed features with their screen positions |
| Material (liquid, fabric, food) | Viscosity or weave, color, translucency, the vessel or surface |
| Abstract | The one material, 2 to 3 named colors, the background |

## 6. Locks

One line per risk. Format: `NAME LOCK: the invariant, positively, + "in every frame"`, then at most one short "never" clause.

| Lock | Guards | Pattern |
|---|---|---|
| FACE | Face changing, ethnicity drifting | `her face never changes; same features from the first frame to the last` |
| PROP (GLASSES, RING, CAP) | Worn items fading or coming off | `her round rose-gold glasses stay ON her face in EVERY frame, including the final close-up` |
| POV | Camera holder appearing | `the only parts of him that enter frame are his right hand in a dark navy sleeve and, when she leans in, his navy-shirt chest` |
| PRESENCE | Contact breaking after a touch | `once his hand touches her, it stays in gentle contact at the side of her neck until the end` |
| SPACE | Subject leaving the mark, set changing | `she stays in this doorway spot the WHOLE video; the wall, picture and door never move` |
| REALISM | CGI, studio or beauty-ad look | see block 7 |
| CAMERA | A second move, a cut, a zoom | `one slow push-in only; no cuts, no zoom jumps` |
| PRODUCT | The object redrawn mid-move | `EXACT same object in every frame; shape and proportions never change` |
| NO TEXT | Garbled labels, signs, letters | `no printed text, labels or logos in any frame` |
| STYLE | Animation sliding toward a default look or photoreal | `same [medium] style, line weight and materials in every frame` |
| PALETTE | Colors creeping | `only these colors in every frame: ...` |
| GEOGRAPHY | Landmarks melting during a move | `the river, church and hills keep their positions relative to each other` |
| SIDES | Two people swapping places or faces | `he stays on the LEFT, she on the RIGHT, in every frame` |
| ANATOMY / MECHANICS | Limbs or wheels breaking at speed | `two arms, two legs, natural joints` / `four wheels, all on the road` |
| PHYSICS | Liquids or cloth behaving wrong | `the honey behaves like real honey: slow, thick, folding over itself` |
| EMPTY ZONE | Motion invading where type will go | `the LEFT two thirds stay calm and dark in every frame` |
| LOOP | A jump when the clip repeats | `the last frame matches the first; motion is cyclical` |

Name the failure in the lock's name, not its body. The body describes the world you want.

## 7. Look

Two families. Pick one per shot and never mix their words.

**Photoreal: the device and the light.**
`REALISM LOCK: real phone video look - warm amber light from the hallway sconces, soft focus, natural skin texture with pores, slight handheld sway, mild compression; no studio light, no sharpening, no beauty filter.`

Name the capture device and a light source you could point at. "Cinematic" alone means teal-orange and a 35 mm feel; "phone video" means slight noise, auto-exposure and a closer, warmer frame; "high-end product photography in motion" means one big soft key and crisp edges. A short "no" list earns its place here, because over-polish is the model's default.

**Made: the medium and its rules.**
`LOOK: stop-motion animation at 12 frames per second, visible fingerprints on the clay, slight frame-to-frame jitter, miniature tabletop set, tiny depth of field, warm practical lamps.`

Name the medium (stylized 3D, 2D cel, watercolor, clay, paper cut-out, abstract glass), then its rules: line, fill, materials, palette, frame-rate feel, light. Describe technique, never a living artist or a specific studio. Photoreal words ("skin pores", "phone video") inside a made look pull it toward uncanny realism.

## 8. Action

`PERFORMANCE: 0-2.5s his right hand (dark navy sleeve, from lower-left) rises and gently touches the side of her NECK; she smiles shyly and her hand rises to hold his there. 2.5-5s she leans her cheek into his hand, eyes half closed. 5-8s she looks up at the lens and whispers a few words in Indonesian.`

Seconds, actor, one verb, the detail that makes it visual. Entry direction for anything that enters (`from lower-left`). Two to four beats per 10 s; a fifth beat gets dropped or rushed. Speech: about 2.5 words per second at most, and short lines, or lips go wrong.

**Two modes.** The above is **choreographed**: timed beats, right for short takes where the action is the point. When a spoken script fills the take (scenario 14), the words set the timing and seconds would fight them. Use **behavioral** mode instead: who they are in visible terms (`talks like she's telling a close friend something she just found out`), a face inventory (blinks, eyebrows lifting on surprising words, a smile breaking mid-sentence, a glance away and back), a hand inventory with sides (`LEFT hand: a pinch when precise, an open palm when explaining`), a rest position between gestures, and "no gesture repeats more than twice". Then tie it to the words: `gestures land on the meaning of the script`.

Without a performer the beats still have actors: light (`0-3s a band of light slides across the bottle from LEFT to RIGHT`), weather (`fog lifts off the river`), material (`the honey folds over itself and settles`), the camera itself (`the drone crests the ridge and the valley opens`). Animated characters act in key poses (`0-2s crouches, ears flat. 2-4s springs up, arms wide`). Abstract shots name the flow (`ribbons drift upward and curl RIGHT, then slow`).

## 9. End state

`Final frame: close on her face, smiling, glasses ON, his hand still at her neck, her hand over his.`

Restate where everything is. This is the frame the next seam may seed from, and the frame most likely to have drifted.

## 10. Voice and audio

`AUDIO: she speaks softly and sweetly in Indonesian, close to the phone mic; quiet hotel corridor hum; no music.`

Only for models that make sound. Say "no music" when you want none, or many models add a bed.

When there's a real script, split it into two blocks:

- **SCRIPT:** `she starts speaking within the first half second and says exactly this, word for word: "..."`. About 2.5 words per second of take, minus half a second at each end.
- **VOICE & DELIVERY:** a new voice (age, accent, energy), pace, intonation, breaths, pitch on surprises, and what it must not sound like (`never reading or selling`). Then sync: `lips in exact sync; expressions and gestures land on the meaning of the words`.

## 11. Requirements (closer)

`REQUIREMENTS: exactly 15 seconds; only the script, no invented, repeated or skipped words; no on-screen text, subtitles or captions; no music; no cuts, graphics or B-roll.`

A short hard list at the end for **output-level** rules: duration, script fidelity, captions, music, cuts, filters. These are things the model adds by default and that aren't part of the scene, so naming them doesn't plant them. Things inside the scene (his face, a second cup) still get positive locks, not a "no" here. Because it sits at the end, this list also re-anchors the essentials where long prompts lose clauses.

## 12. Intent (closer)

`INTENT: a real creator's spontaneous Reel from her armchair at night. If anything has to give, keep in this order: her identity, the lip sync, the natural gestures, then the phone look.`

One sentence of what the result must feel like, then a priority order. The model makes trade-offs either way; this tells it which. Use it for any long or busy prompt.

## What to cut

- **Personality adjectives.** "Charismatic, confident, expressive" can't be rendered; the behaviors that show them can.
- **Adjective stacks.** "Stunning, gorgeous, beautiful woman" adds nothing a model can render and pushes it toward the stock-photo average.
- **Lens jargon that fights the device.** "85 mm f/1.2" in a phone-POV prompt contradicts "phone video". Pick one.
- **Words you need spelled.** Text, labels, logos and UI go on in code (`/kinetic-type`, `/stageshow`), not in the prompt.
- **Story the camera can't see.** "She has missed him all week" is not renderable; "she smiles before he speaks" is.
- **Quality words.** "8K, masterpiece, ultra-detailed" pull toward the over-sharpened look the realism block is fighting.
