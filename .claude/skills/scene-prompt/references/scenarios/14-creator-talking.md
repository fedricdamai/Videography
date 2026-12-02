# 14. Creator talking ("yapping" talking head)

**Use for:** a creator-style person talking to their phone for 10 to 15 s in one take, with a script, lively face and hands. Social reels, UGC-style ads, a recurring persona series. The calm, still presenter is scenario 2; this one moves.

**Benchmark #2.** A shared "yapping AI influencer" prompt for a 15 s single take on a model that generates voice. It works for different reasons than the hotel prompt: the **script** sets the timing, and the performance is described as **behavior** (what she does often, how she sounds) instead of timed beats. Five things it does that every prompt in this scenario should copy:

1. **Slots.** `{image1}` and `{script}` turn one prompt into a series. The look is locked once; each episode swaps only the script.
2. **Exact script, with rules around it.** Word for word, start speaking immediately, no invented, repeated or skipped words.
3. **A voice and delivery block.** A new voice, conversational pacing, breaths, pitch moves, "talking to a friend, not reading or recording an ad".
4. **A behavior inventory** for face and the free hand: eyebrows, blinks, eye-widening, smiles, tilts, nods, glances away; pinch, open palm, point. Plus "synchronized with the meaning of the script".
5. **Closers.** A hard REQUIREMENTS list (duration, captions, cuts, music, filters) and an INTENT line saying what the result must feel like and what wins if something has to give.

What it leaves open, and what expansion fixes:

| Gap | Fix |
|---|---|
| "iPhone front-camera" but a medium-wide seated frame: who holds the phone? | `iPhone propped on a small tripod on the coffee table, about 1.2 m away`; no hand holds it |
| "one knee raised", "her free hand": which side? | LEFT knee up; mic in her RIGHT hand; the LEFT hand gestures |
| The mic is described once | MIC LOCK: in her RIGHT hand, near her lips, in EVERY frame, never switches hands |
| Personality as adjectives ("charismatic, confident") | Behaviors you can see, tied to moments in the script |
| No space positions | Curtains behind her on the LEFT, paneling and LED strip on the RIGHT |
| No end state | The last frame after the last word |
| No platform safe zone | Nothing important in the bottom fifth, where Reels buttons and caption sit |
| "Hyper-realistic" | Cut; the look block already says what real means |

## Block map

- **Using:** Format, Viewpoint (mounted phone, front camera), Space, Framing (safe zones), Subject (from `{image1}`), Wardrobe, Locks (SUBJECT, the held PROP, HANDS, SPACE), Look (photoreal phone at night), Performance in **behavioral mode**, Script, Voice and delivery, End, Requirements, Intent
- **Skipping:** POV (no holder), Continuity (one take; if the model can't do 15 s, cut to a second angle, never seam mid-sentence), timed beats (the script times it)

## Questions to answer

- Who is `{image1}`? A generated person, or a real person with written permission. Nobody else. To build a new character (mood board, persona sheet, still, reference set), follow `../character-and-ugc.md` first.
- Which hand holds the mic or phone or product, and which gestures?
- Pose: which knee, which way the chair is angled?
- Script length: at a conversational 2.5 words per second, 15 s holds about 32 to 38 words. Longer scripts get rushed or cut.
- Voice: age, accent, energy. "A new voice" unless a permissioned voice is supplied.
- Where will this be posted? That sets aspect and safe zones.

## Script rules

- Write it as speech: contractions, a filler or two ("okay so", "honestly"), sentence fragments, one rhetorical question.
- Punctuation is direction: a comma is a breath, a dash-like pause can be written as "...", a question mark lifts the pitch.
- One surprise word per sentence for the eyebrows and eye-widening to land on.
- Spell out numbers the way they're said ("three hundred bucks", not "$300").
- No brand or product names you can't verify the model pronounces; test once.

## Disclosure

Realistic AI people posted as if they were real creators must carry the platform's AI-generated label. In brand videos the character shows, explains and reacts; it never claims time used, personal results, or to be a customer. Rules and line rewrites: `../character-and-ugc.md`.

## The template

Fill the brackets once per persona; swap only `{script}` per episode.

```text
Vertical 9:16, ONE single continuous take, exactly 15 seconds: an authentic Instagram Reel recorded at night on an iPhone front camera propped on a small tripod about 1.2 meters in front of her, slightly below eye level; no hand holds the phone; no camera move, no cut.
SUBJECT LOCK: the woman in {image1}, EXACT same person in every frame: {image1} is the only identity reference; her face, hairstyle, skin tone and body never change or drift into a different person.
SPACE: she sits in a textured beige bouclé armchair angled slightly toward the camera, her LEFT knee raised to her chest, her RIGHT leg relaxed down, wearing an oversized oatmeal cable-knit sweater and loose charcoal lounge trousers; behind her on the LEFT, floor-to-ceiling gray linen curtains; behind her on the RIGHT, dark walnut paneling with a warm amber LED strip along its top edge. She stays seated the WHOLE video.
FRAMING: medium-wide: her head, upper body, both hands and raised LEFT knee in every frame; generous empty space above her head; nothing important in the bottom fifth.
MIC LOCK: she holds a small white wired earphone mic in her RIGHT hand just below her lips in EVERY frame, its thin cable hanging in a loose curve across her sweater; it never switches hands.
HANDS LOCK: her LEFT hand does all the gestures; five fingers on each hand, natural joints.
PERFORMANCE: she talks like she's telling a close friend something she just found out: warm, sure of herself, a little playful. Throughout: natural blinking; eyebrows lifting on the surprising words; a quick eye-widening on the key reveal; a smile breaking mid-sentence; small head tilts and nods on emphasis; once or twice a glance to the upper LEFT, then back to the lens. Her LEFT hand: a small pinch when precise, an open palm toward the lens when explaining, a quick point at the lens on "you"; between gestures it rests on her knee. Head and shoulders stay loose and alive; no gesture repeats more than twice.
LOOK: real iPhone front-camera video at night: warm amber LED light behind her on the RIGHT, a soft lamp off-frame LEFT on her face, natural shadows, visible skin pores, subtle low-light noise, phone compression, slight motion blur on fast hand moves; no beauty filter, no skin smoothing.
SCRIPT: she starts speaking within the first half second and says exactly this, word for word: "{script}"
VOICE & DELIVERY: a new, realistic female voice, [late 20s, neutral American accent]; conversational pace, dynamic intonation, small breaths between thoughts, pitch lifting on the surprises; talking to a friend, never reading or selling. Lips in exact sync; eyebrows, smiles and gestures land on the meaning of the words.
Final frame: after the last word, mic still in her RIGHT hand, a small knowing smile at the lens, LEFT hand on her knee.
REQUIREMENTS: exactly 15 seconds; only the script, no invented, repeated or skipped words; no on-screen text, subtitles or captions; no music; no cuts, graphics or B-roll; no distorted hands; no exaggerated acting.
INTENT: a real creator's spontaneous Reel from her armchair at night. If anything has to give, keep in this order: her identity, the lip sync, the natural gestures, then the phone look.
```

About 535 words before the script, a little longer than the benchmark and past this skill's usual 500-word ceiling. Every line is a lock, a position or a behavior, and the REQUIREMENTS and INTENT closers restate the essentials at the end, which is what protects a long prompt from losing its tail. If the model still drops the end, shorten LOOK and PERFORMANCE first; never cut the script rules, REQUIREMENTS or INTENT.

## Example script for the slot

Thirty-four words, about 14 s at a conversational pace:

```text
Okay so, I finally tried the thing everyone keeps posting about. Honestly? I thought it was hype. It's not. I got the whole week planned in like... ten minutes. You need this.
```

Surprise words for the face to land on: "Honestly?", "It's not.", "ten minutes", "You".
