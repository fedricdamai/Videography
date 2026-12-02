# Worked example: rooftop at dusk, one take, two generations

Request: "POV, my friend on a rooftop at sunset, I hand her a coffee, she sips and laughs. Make it feel like a real phone clip. 12 seconds."

## Brief (short form)

- **Gate:** generated fictional woman, mid-20s. No real likeness.
- **Camera:** friend-POV handheld phone, standing, about 1 m away, gentle sway, one slow push-in in Part 2.
- **Space:** she sits on a low concrete ledge, city skyline soft behind her; a potted olive tree on the LEFT edge of frame beside her shoulder (anchor); a string of bulb lights crossing the top of the frame on the RIGHT.
- **Identity string:** `the woman in the reference image, EXACT same person in every frame: identical Filipino face, light freckles across her nose, small silver hoop in her LEFT ear only, shoulder-length straight black hair tucked behind her LEFT ear, oversized faded green denim jacket over a white tee, chipped red nail polish`
- **New element:** his hand with a paper coffee cup. It enters at 4 s.
- **Risks:** hoop moves ears, cup vanishes, his face appears, she stands up, sunset turns studio.

## Seam plan

| Seg | Source | Generated | Used | What enters | Must survive |
|---|---|---|---|---|---|
| 1 | keyframe | 6 s | 0 to 3.8 s | nothing | face, hoop, jacket, ledge, light |
| 2 | seam frame at ~3.8 s | 8 s | all | his hand and the cup, from lower-right | everything above, plus the cup until the end |

The seam sits while she is still talking to camera and before the hand appears. The cup is born in Part 2 and never crosses a seam.

## Prompt, Part 1

```text
Vertical 9:16, ONE single continuous take, 6 seconds. Friend-POV handheld phone video at dusk on a city rooftop: the camera IS her friend standing about one meter in front of her, gentle handheld sway only; she is NOT holding the camera. She sits on a low concrete ledge, the city skyline soft and out of focus behind her, a potted olive tree on the LEFT edge of the frame beside her shoulder, a string of warm bulb lights across the top RIGHT. She stays seated on this ledge the WHOLE video.
SUBJECT LOCK: the woman in the reference image, EXACT same person in every frame: identical Filipino face, light freckles across her nose, small silver hoop in her LEFT ear only, shoulder-length straight black hair tucked behind her LEFT ear, oversized faded green denim jacket over a white tee, chipped red nail polish.
FACE LOCK: her face never changes from the first frame to the last.
REALISM LOCK: real phone video, low golden sun from the RIGHT rimming her hair, soft focus, natural skin texture, mild compression; no studio light, no beauty filter.
PERFORMANCE: 0-3s she talks to the lens, relaxed, half-smiling, hands resting on her knees. 3-6s she pauses, looks just past the lens as if she sees something coming, mouth closed, still smiling.
Final frame: medium close-up, she looks just past the lens, mouth closed, hands on her knees.
AUDIO: she speaks casually in English, close to the phone mic; light wind, distant traffic; no music.
```

## Prompt, Part 2

```text
Vertical 9:16, ONE single continuous take, 8 seconds, that CONTINUES seamlessly from the reference photo: the reference is the exact previous moment of this same scene, same ledge, olive tree on the LEFT, bulb lights top RIGHT, same golden light; begin EXACTLY from that frame and flow on without any jump or cut. The camera IS her friend (friend-POV handheld phone) with ONE very slow continuous push-in across the whole take.
POV LOCK: the only part of him that enters frame is his right hand in a grey hoodie sleeve, from the lower-RIGHT.
SUBJECT LOCK: the woman in the reference image, EXACT same person in every frame: identical Filipino face, light freckles across her nose, small silver hoop in her LEFT ear only, shoulder-length straight black hair tucked behind her LEFT ear, oversized faded green denim jacket over a white tee, chipped red nail polish.
FACE LOCK: her face never changes.
CUP LOCK: once she takes the white paper coffee cup, it stays in her hands in every frame until the end.
REALISM LOCK: real phone video, low golden sun from the RIGHT, soft focus, natural skin texture; no studio light.
PERFORMANCE: 0-2.5s his right hand rises from lower-right holding a white paper coffee cup toward her; she reaches out with both hands and takes it. 2.5-5s she lifts it and takes a small sip, eyes on the lens over the rim. 5-8s she lowers the cup and laughs, shoulders shaking, holding the cup in both hands in her lap.
Final frame: close-up, she is laughing, cup in both hands in her lap, hoop in her LEFT ear, olive tree at the LEFT edge.
AUDIO: a soft laugh; light wind, distant traffic; no music.
```

## Why it holds

- The cup enters after the seam, so it cannot vanish across one.
- The hoop is written `LEFT ear only` in both prompts, word for word, because earrings flip sides.
- The olive tree gives the model, and you, a fixed point to check drift against at the seam.
- Part 1 ends on a still, mouth-closed look past the lens: a clean seed and a motivated reason for the hand to arrive.
- Each part has one camera behavior: sway in Part 1, one slow push-in in Part 2.
