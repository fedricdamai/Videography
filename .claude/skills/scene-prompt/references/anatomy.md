# Anatomy of a scene prompt

Ten blocks, always in this order. The order matters. Models weight the start of a prompt most and drop clauses from the end first, so the things that set the whole frame come first and the things that only matter late come last, restated where they matter.

Grounding: Google's Veo guide builds prompts from cinematography, subject, action, context and style, and says image-to-video prompts should spend their words on movement because the image already carries subject, scene and style. Third-party Kling and Seedance guides agree on first-frame pinning, last-frame chaining and restating the end state. Model names and limits move fast: check the model's current docs before relying on a number.

## 1. Format

`Landscape 16:9, ONE single continuous take, 8 seconds.`

Aspect first, because it sets every composition decision after it. "ONE single continuous take" stops the model from inventing a cut, which many models do on their own past 5 s.

## 2. Continuity (every segment after the first)

`ONE single continuous take that CONTINUES seamlessly from the reference photo - the reference is the exact previous moment of this same scene: same spot, same wall on the LEFT, same warm light; begin EXACTLY from that frame and flow on without any jump or cut.`

Without this, the model treats the seed as a style reference and re-stages the scene. Repeat the two or three space anchors here, short.

## 3. Camera

`The camera IS the boyfriend (boyfriend-POV handheld phone video) standing in front of her at arm's length, with ONE very slow continuous push-in across the whole take.`

Name the holder, the distance and the one move. A holder explains shake and framing better than any shake adjective. "The camera IS X" also tells the model the subject is not holding it, which stops selfie framing.

## 4. Space

`She leans with her back against the wallpapered wall on the LEFT side of the frame, a framed picture hanging right beside her head; a dark wooden door and warm corridor depth to the RIGHT. She stays in this spot the WHOLE video.`

Screen-left, screen-right, depth, and one anchor object near the subject. The anchor is the trick: a picture frame beside her head gives the model a fixed point to keep relative position against, and gives you a fixed point to check drift against. Add where the subject stays, or the model will walk her down the corridor.

## 5. Subject: the identity string

`SUBJECT LOCK: the woman in the reference image - EXACT same person in every frame: identical Indonesian face, dewy skin with pink blush, glossy coral-pink lips, freckles, small mole on her LEFT cheek, wavy bob with balayage, round rose-gold glasses ON, beige camisole under an open cream knit cardigan, tiny pendant necklace.`

Five to eight features, ordered face first, then the mark, hair, prop, outfit. Choose features the model can lose: a mole flips sides, glasses come off, balayage turns solid, a face origin drifts toward the training average. Skip features it can't lose (two eyes). Paste the identical string into every segment. Changing one word between segments invites the model to change the person.

With a keyframe, keep it to the features that drift. Without one, it carries the whole look and can run longer.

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

Name the failure in the lock's name, not its body. The body describes the world you want.

## 7. Realism

`REALISM LOCK: real phone video look - warm amber light from the hallway sconces, soft focus, natural skin texture with pores, slight handheld sway, mild compression; no studio light, no sharpening, no beauty filter.`

Name the capture device and a light source you could point at. "Cinematic" alone means teal-orange and a 35 mm feel; "phone video" means slight noise, auto-exposure and a closer, warmer frame. This is the one block where a short "no" list earns its place, because the failure (over-polish) is the model's default.

## 8. Performance

`PERFORMANCE: 0-2.5s his right hand (dark navy sleeve, from lower-left) rises and gently touches the side of her NECK; she smiles shyly and her hand rises to hold his there. 2.5-5s she leans her cheek into his hand, eyes half closed. 5-8s she looks up at the lens and whispers a few words in Indonesian.`

Seconds, actor, one verb, the detail that makes it visual. Entry direction for anything that enters (`from lower-left`). Two to four beats per 10 s; a fifth beat gets dropped or rushed. Speech: about 2.5 words per second at most, and short lines, or lips go wrong.

## 9. End state

`Final frame: close on her face, smiling, glasses ON, his hand still at her neck, her hand over his.`

Restate where everything is. This is the frame the next seam may seed from, and the frame most likely to have drifted.

## 10. Audio

`AUDIO: she speaks softly and sweetly in Indonesian, close to the phone mic; quiet hotel corridor hum; no music.`

Only for models that make sound. Put the actual words in quotes when the model can speak them. Say "no music" when you want none, or many models add a bed.

## What to cut

- **Adjective stacks.** "Stunning, gorgeous, beautiful woman" adds nothing a model can render and pushes it toward the stock-photo average.
- **Lens jargon that fights the device.** "85 mm f/1.2" in a phone-POV prompt contradicts "phone video". Pick one.
- **Story the camera can't see.** "She has missed him all week" is not renderable; "she smiles before he speaks" is.
- **Quality words.** "8K, masterpiece, ultra-detailed" pull toward the over-sharpened look the realism block is fighting.
