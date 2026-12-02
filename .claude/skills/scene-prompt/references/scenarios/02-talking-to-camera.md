# 2. Talking to camera

**Use for:** a calm presenter, founder, teacher or host speaking straight to the lens, hands still. Fictional people, or real ones with written permission. For a lively creator who gestures, glances away and "yaps" to their phone, use `14-creator-talking.md`.

## Block map

- **Using:** Format, Viewpoint (mounted), Space, Subject (person + background), Locks (SUBJECT, FACE, EYE LINE, HANDS, SPACE, BACKGROUND), Look (photoreal), Action (spoken lines), End, Audio
- **Skipping:** POV LOCK (nobody holds the camera), PRESENCE (no contact). Continuity only if the talk runs past one generation; prefer cutting to a second angle instead.

## Questions to answer

- Seated or standing? What's behind them, LEFT and RIGHT, and what's the anchor in the background?
- Framing: medium close-up (chest up) is the safe default for lips.
- The exact words, short enough: at most about 2.5 words per second.
- What do the hands do? Still is safest; one gesture, timed, at most.
- Key light direction and source; the camera type the look implies.

## Traps

Lips smear on long lines; hands grow fingers mid-gesture; eyes drift off lens; background shelves rearrange; the person sways out of frame.

**Better path for real scripts:** generate the performance, then fix lips with `media-use generate --type lipsync`, or use `--type avatar` with a permissioned photo.

## Example

**Normal prompt:** `a founder talking to camera in her office explaining why she built the app`

**Assumptions:** fictional woman in her 40s; 16:9 for YouTube and LinkedIn; seated at a desk; two short lines in 8 s; audio made by the model; music added later.

```text
Landscape 16:9, ONE single continuous take, 8 seconds. Tripod, locked off at eye level, medium close-up from mid-chest up, with ONE very slow continuous push-in across the whole take, barely noticeable; no handheld shake, no cut. She sits behind a pale oak desk in a small bright studio office; over her LEFT shoulder, a tall white bookshelf with a few books lying flat and a small trailing pothos plant; over her RIGHT shoulder, a large window with sheer white curtains, daylight glowing through them; the background is softly out of focus. She stays seated in this exact spot the WHOLE video, centered in the frame.
SUBJECT LOCK: EXACT same woman in every frame: early 40s, Nigerian, warm deep-brown skin with a natural satin finish, short natural coily hair shaped into a neat rounded afro, thin gold-rimmed rectangular glasses, small gold stud earrings, a rust-orange crew-neck knit sweater over a white collar peeking out at the neck.
FACE LOCK: her face never changes and never drifts into a different person, from the first frame to the last.
GLASSES LOCK: her thin gold-rimmed glasses stay ON in EVERY frame.
EYE LINE LOCK: she looks straight into the lens in every frame, except one short glance down at 4s.
HANDS: both hands rest folded on the desk edge, still, at the bottom of the frame; they never rise above the desk.
BACKGROUND LOCK: the bookshelf stays over her LEFT shoulder and the window over her RIGHT in every frame; nothing in the background moves.
LOOK: clean mirrorless-camera interview video, soft daylight from the window on the RIGHT as the key light, a gentle fill from the LEFT, natural skin texture, shallow depth of field, true-to-life color; no studio glare, no beauty filter, no sharpening.
PERFORMANCE: 0-3.5s she says, warmly and steadily, "I spent ten years chasing invoices." 3.5-4.5s a small knowing smile, a short glance down at the desk, then back to the lens. 4.5-7.5s she says, more firmly, "So I built the thing I needed." 7.5-8s mouth closes, a slight nod.
Final frame: medium close-up, slightly tighter than the start, she looks into the lens, mouth closed, glasses ON, hands folded on the desk, bookshelf LEFT, window RIGHT.
AUDIO: her voice, clear and close, a calm Lagos-English accent; a quiet room with faint air; no music.
```

**Why it holds:** two short lines at about 2 words per second keep the lips clean; hands are locked below the desk line so they can't sprout fingers; the glance is the one allowed exception to the eye line and it's timed.
