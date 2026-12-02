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
| Product changes shape mid-orbit | No product seed, or the move is too big | Seed from a real photo or render; PRODUCT LOCK; orbit 60 degrees, not 360 |
| Label turns to gibberish | The model is drawing text | NO TEXT lock; generate a blank product and add the label in code |
| Reflections show a studio or a person | The model fills reflections with its training | Name what the reflection shows: "reflects only a soft white softbox" |
| Liquid looks like jelly or smoke | Physics not named | PHYSICS lock naming the real material and its speed |
| Buildings or hills melt during a drone move | Move too fast, landmarks unnamed | GEOGRAPHY lock with screen positions; slower move |
| Horizon tilts | Drone or crane move without a level | "horizon stays level in every frame" |
| Animated character slides toward a generic studio look | Style named by vibe, not by rules | Name the medium's rules (materials, proportions, line); seed from a character sheet |
| Animation turns semi-photoreal | Photoreal words leaked into a made look | Remove device, pore and lens words; STYLE LOCK |
| Clay or stop-motion looks like smooth CGI | Frame-rate feel missing | "12 frames per second, frame-to-frame jitter, fingerprints in the clay" |
| 2D line or palette wobbles | No line or palette rule | LINE and PALETTE locks with the exact colors |
| Abstract shot turns to mush | Too many forms, no flow | One material, 2 to 3 colors, one direction of flow |
| Faces or letters hide in abstract forms | Pareidolia in the model | "purely abstract forms; no faces, figures or letters" |
| Loop jumps when it repeats | Last frame doesn't match first | LOOP lock; give the same frame as first and last; or crossfade in HyperFrames |
| Morph fades instead of transforming | Model took the easy path | "one continuous transformation, no fade, no cut"; name what becomes what |
| Morph invents a third object | Start and end don't share composition | Match position, size and angle of the main shape in both frames |
| Two people swap faces or sides | Identities too alike, sides unnamed | SIDES lock; make them differ in two obvious ways; one acts per beat |
| Limbs fuse or wheels spin backwards at speed | Real-time fast action | Slow motion; ANATOMY or MECHANICS lock; one action per take |
| Invented, skipped or repeated words | Script too long, or no fidelity rule | About 2.5 words per second; "word for word, no invented, repeated or skipped words" in SCRIPT and REQUIREMENTS |
| Late start, dead air at the top | No start rule | "starts speaking within the first half second" |
| Talking head looks frozen or robotic | Choreographed beats or "hands still" on a lively creator | Behavioral mode: face and hand inventory, rest position, "no gesture repeats more than twice" |
| Same gesture loops | Inventory too short | Three or more distinct gestures, each tied to a kind of moment |
| Held mic or product switches hands | Side never named | Lock it to a hand by side, "never switches hands" |
| Sounds like an ad read | Delivery described by quality, not by contrast | "talking to a friend, never reading or selling"; breaths; filler words in the script |
| Captions or music appear | Output defaults | REQUIREMENTS closer: no subtitles, captions or music |
| Refused for content policy | Wording reads as unsafe | One reworded try that states adults and the non-explicit action plainly; then stop and ask |
