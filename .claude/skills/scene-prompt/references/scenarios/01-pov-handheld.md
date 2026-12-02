# 1. POV / handheld with a person

**Use for:** a person filmed by someone who is in the scene. Boyfriend or girlfriend POV, a friend's phone, UGC, lifestyle ads. The benchmark prompt the person shared is this scenario.

## Block map

- **Using:** Format, Continuity (Part 2+), Viewpoint (held), Space, Subject (person), Locks (SUBJECT, FACE, worn PROP, POV, SPACE, REALISM, PRESENCE once contact starts), Look (photoreal, phone), Action, End, Audio
- **Skipping:** nothing usually. This is the densest scenario because a person, a holder and contact all carry risk.

## Questions to answer

- Who holds the camera, standing or sitting, how far away? What of them may enter frame (hand, sleeve color, chest), and from which edge?
- Where is the subject, and what stops them walking off (a wall, a ledge, a doorway)?
- What's LEFT, RIGHT, behind, and the anchor object beside the head?
- The 8 to 10 features of the person: face origin, skin finish, lips, marks and their side, hair, worn prop, two clothing layers, jewelry.
- What enters or touches, and when? That's where the seam goes, just before.
- What's the light source you could point at?
- What do they say, in which language, how?

## Traps

Holder's face appears; selfie framing; subject wanders into the depth; prop comes off; contact breaks at a seam; looks like a beauty ad.

## Example

**Normal prompt:** `POV my friend on a rooftop at sunset, I hand her a coffee, she sips and laughs, real phone feel, 12 seconds`

**Assumptions:** generated fictional woman in her mid-20s; vertical 9:16 for social; friend stands about one meter away; the cup is the new element so it enters after the seam; English speech; no music.

**Seam plan:**

| Seg | Source | Generated | Used | What enters | Must survive |
|---|---|---|---|---|---|
| 1 | keyframe | 6 s | 0 to 3.8 s | nothing | face, hoop, jacket, ledge, olive tree, light |
| 2 | seam frame at ~3.8 s | 8 s | all | his hand and the cup, from lower-RIGHT | everything above, plus the cup until the end |

**Part 1:**

```text
Vertical 9:16, ONE single continuous take, 6 seconds, friend-POV handheld phone video at dusk on a city rooftop. She sits on a low, weathered concrete ledge with her feet on the gravel roof; a potted olive tree in a terracotta pot stands on the LEFT edge of the frame right beside her shoulder; a string of warm round bulb lights sags across the top RIGHT of the frame; behind her, the city skyline is soft and out of focus under an orange-pink sky. She stays seated on this ledge the WHOLE video; she never stands, never walks. The camera IS her friend standing about one meter in front of her at chest height; she is NOT holding the camera; only gentle handheld sway, no zoom, no cut.
REALISM LOCK: real phone video look - low golden sun from the RIGHT rimming her hair, warm skin, soft focus, natural skin texture with pores, mild phone compression, slight auto-exposure breathing; no studio light, no sharpening, no beauty filter.
SUBJECT LOCK: the woman in the reference image, EXACT same person in every frame: identical Filipino face, light freckles across her nose and cheeks, natural brows, bare lips with a little balm shine, small silver hoop in her LEFT ear only, shoulder-length straight black hair tucked behind her LEFT ear, oversized faded green denim jacket with the sleeves pushed up over a plain white crew-neck tee, chipped red nail polish, thin black hair tie on her RIGHT wrist.
FACE LOCK: her face never changes and never drifts into a different person, from the first frame to the last.
HOOP LOCK: the single silver hoop stays in her LEFT ear in EVERY frame.
PERFORMANCE: 0-3s she talks to the lens, relaxed and half-smiling, both hands resting on her knees, lips moving naturally. 3-6s she stops talking, glances just past the lens to the RIGHT as if she sees something coming toward her, mouth closed, still smiling.
Final frame: medium close-up, she looks just past the lens to the RIGHT, mouth closed, hands on her knees, olive tree on the LEFT edge, hoop in her LEFT ear.
AUDIO: she speaks casually in English, close to the phone mic; light rooftop wind; distant city traffic; no music.
```

**Part 2:**

```text
Vertical 9:16, ONE single continuous take, 8 seconds, that CONTINUES seamlessly from the reference photo: the reference is the exact previous moment of this same scene, same concrete ledge, olive tree on the LEFT edge beside her shoulder, bulb lights across the top RIGHT, same low golden sun from the RIGHT; begin EXACTLY from that frame and flow on without any jump or cut. The camera IS her friend (friend-POV handheld phone video) standing about one meter in front of her, with ONE very slow continuous push-in across the whole take, ending in a close-up. She stays seated on the ledge the WHOLE video.
POV LOCK: her friend's face and body NEVER appear; the only part of him that may enter the frame is his right hand in a grey hoodie sleeve, entering from the lower-RIGHT corner.
REALISM LOCK: real phone video look - low golden sun from the RIGHT, warm skin, soft focus, natural skin texture with pores, mild phone compression; no studio light, no sharpening, no beauty filter.
SUBJECT LOCK: the woman in the reference image, EXACT same person in every frame: identical Filipino face, light freckles across her nose and cheeks, natural brows, bare lips with a little balm shine, small silver hoop in her LEFT ear only, shoulder-length straight black hair tucked behind her LEFT ear, oversized faded green denim jacket with the sleeves pushed up over a plain white crew-neck tee, chipped red nail polish, thin black hair tie on her RIGHT wrist.
FACE LOCK: her face never changes, including the final close-up.
HOOP LOCK: the single silver hoop stays in her LEFT ear in EVERY frame.
CUP LOCK: once she takes the plain white paper coffee cup with a brown sleeve, it stays in her hands in EVERY frame until the end; it never disappears, never duplicates.
PERFORMANCE: 0-2.5s his right hand in a grey hoodie sleeve rises from the lower-RIGHT corner holding a plain white paper coffee cup with a brown sleeve toward her; she reaches out with both hands and takes it, fingers wrapping around the sleeve; his hand withdraws out of frame lower-RIGHT. 2.5-5s she lifts the cup and takes a small careful sip, eyes on the lens over the rim, a wisp of steam rising. 5-8s she lowers the cup to her lap and laughs, eyes crinkling, shoulders shaking, both hands still around the cup.
Final frame: close-up, she is laughing, the white cup held in both hands in her lap, hoop in her LEFT ear, a sliver of the olive tree at the LEFT edge, golden rim light in her hair.
AUDIO: a soft surprised "oh, thank you" then a laugh; light rooftop wind; distant traffic; no music.
```

**Why it holds:** the cup enters after the seam and never crosses one; the hoop is in SUBJECT, its own LOCK and the final frame; the olive tree pins the space at the seam; Part 1 ends on a still, mouth-closed glance that motivates the hand.
