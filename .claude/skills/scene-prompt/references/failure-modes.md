# Failure modes and fixes

Generate again only for a fault you can name. Find it here, apply the fix, try once more.

| You see | Why | Fix |
|---|---|---|
| A prop vanishes at the join (glasses gone, hand gone) | The seam sits during contact or while the prop matters | Move the seam to the beat before the entrance. Add a PROP or PRESENCE LOCK with "in every frame, including the final close-up" |
| A prop fades mid-take | Lock missing, or only stated once at the start | Lock it, and restate it in the end-state beat |
| The face slowly changes | Long take, weak identity string, or the string changed between segments | Shorter takes; 5 to 8 drift-prone features; identical string in every prompt; seed from a sharp PNG |
| The face drifts toward a generic or Western look | The model's average wins where the prompt is vague | Name the face origin and two specific marks (mole side, freckles). Add FACE LOCK: "never drifts into a different person" |
| The mole or part flips sides | Mirrored training data | Say `LEFT cheek` in caps; check the seed isn't mirrored (selfie seeds often are) |
| The camera holder's face appears | POV written as a negative only | POV LOCK, positively: list exactly which parts of him may enter, and from where |
| The subject holds the camera (selfie framing) | Model assumed a selfie | `The camera IS the boyfriend; she is NOT holding the camera` |
| The subject walks off down the corridor | Depth invites motion | SPACE LOCK: "she stays in this spot the WHOLE video" |
| A cut appears inside the take | Long generation, or several actions read as several shots | "ONE single continuous take" at the start; fewer beats; one camera move |
| Camera move finishes early, then freezes | Move not stretched | "very slow, continuous across the whole take" |
| Looks like an ad or CGI | Quality words, studio words, no device | REALISM LOCK naming the device and a light source; cut "8K", "cinematic", "perfect" |
| Hands melt or gain fingers | Hands doing too much | One hand, one action, slow. Keep hands still during speech |
| Lips out of sync, mush | Line too long for the beat | Under 2.5 words per second; short lines; or lipsync after (`media-use generate --type lipsync`) |
| Part 2 opens with a jump | Continuity block missing, or the seed played twice | Add the continuity block; trim Part 1 one frame earlier |
| Part 2 is brighter or cooler | Each generation re-exposes | Match grade in the join, before any look |
| Beats come late or get skipped | Too many beats, or the last ones got dropped | Two to four beats per 10 s; shorten the prompt so the end survives |
| Extra people appear in the background | Depth with nothing in it | "the corridor behind her is empty" |
| Text, signs or logos turn to gibberish | Models can't spell reliably | Remove signs from the scene, or add text later in HyperFrames |
| Refused for content policy | Wording reads as unsafe | One reworded try that states adults and the non-explicit action plainly; then stop and ask |
