# 3. Two people, one scene

**Use for:** dialogue, handoffs, couples, a barista and a customer, a doctor and a patient.

## Block map

- **Using:** Format, Continuity (Part 2+), Viewpoint (mounted or held), Space, Subject (one identity string per person, each tied to a side), Locks (SIDES, FACE per person, EYE LINE, the passed PROP, SPACE, REALISM), Look, Action (one person acts per beat), End, Audio
- **Skipping:** POV LOCK unless the camera is one of them; PRESENCE unless they touch.

## Questions to answer

- Who is on the LEFT, who on the RIGHT, and from whose side is the camera?
- Two obvious differences between them (hair color, clothing color, height) so the model can't merge them.
- What passes between them, and when? That's the seam, just before.
- Who speaks or acts in each beat? Only one at a time.

## Traps

Faces average together; they swap sides; a passed object duplicates or vanishes; both talk at once and the lips mush.

## Example

**Normal prompt:** `a barista hands a customer her coffee and they both laugh`

**Assumptions:** fictional adults; 16:9; camera on a tripod at the end of the counter, side-on two-shot; the cup is the new element, so the seam sits before it leaves the barista's hand; 10 s total.

**Seam plan:**

| Seg | Source | Generated | Used | What enters or passes | Must survive |
|---|---|---|---|---|---|
| 1 | keyframe | 5 s | 0 to 3.5 s | nothing; the cup is already in his hand | both faces, both sides, counter, espresso machine |
| 2 | seam frame at ~3.5 s | 7 s | 0 to 6.5 s | the cup crosses the counter | everything above, plus the cup in her hands to the end |

**Part 1:**

```text
Landscape 16:9, ONE single continuous take, 5 seconds. Tripod, locked off at standing eye level at the end of a coffee-shop counter, a side-on two-shot, both people framed from the waist up; no camera move, no cut. A light pale-wood counter runs across the lower third of the frame; on the LEFT side of the counter, behind it, the barista; on the RIGHT side, in front of it, the customer; behind the barista, a matte black espresso machine and a shelf of stacked white cups; behind the customer, a big street window with soft morning daylight. Both stay in these spots the WHOLE video.
SIDES LOCK: the barista stays on the LEFT behind the counter and the customer stays on the RIGHT in front of it, in EVERY frame; they never switch places.
BARISTA, on the LEFT: EXACT same man in every frame: early 30s, Korean, short black hair pushed back, a thin silver chain, a rust-brown canvas apron over a white long-sleeve tee with the sleeves pushed up.
CUSTOMER, on the RIGHT: EXACT same woman in every frame: late 20s, Black British, shoulder-length box braids tied half up, small gold hoops, a long camel wool coat open over a black turtleneck, a leather tote on her RIGHT shoulder.
FACE LOCK: neither face ever changes; they never blend into each other.
REALISM LOCK: real documentary video, soft cool morning daylight from the window on the RIGHT, warm practical light over the counter, natural skin texture, gentle film-like contrast; no studio light, no beauty filter.
PERFORMANCE: 0-2.5s the barista on the LEFT finishes a latte, holding a plain white ceramic takeaway cup with a cardboard sleeve in his RIGHT hand, and looks up at her with a grin. 2.5-5s the customer on the RIGHT says "is that a heart or a potato?", eyebrows raised, smiling; the barista freezes mid-reach, the cup still in his hand over his side of the counter.
Final frame: side-on two-shot, barista LEFT holding the cup over his side of the counter, customer RIGHT smiling, both looking at each other.
AUDIO: her line, playful; quiet café murmur; the hiss of a steam wand far off; no music.
```

**Part 2:**

```text
Landscape 16:9, ONE single continuous take, 7 seconds, that CONTINUES seamlessly from the reference photo: the reference is the exact previous moment of this same scene, same counter, barista on the LEFT behind it, customer on the RIGHT in front of it, espresso machine behind him, street window behind her; begin EXACTLY from that frame and flow on without any jump or cut. Tripod, locked off, side-on two-shot; no camera move.
SIDES LOCK: the barista stays on the LEFT behind the counter and the customer stays on the RIGHT in front of it, in EVERY frame; they never switch places.
BARISTA, on the LEFT: EXACT same man in every frame: early 30s, Korean, short black hair pushed back, a thin silver chain, a rust-brown canvas apron over a white long-sleeve tee with the sleeves pushed up.
CUSTOMER, on the RIGHT: EXACT same woman in every frame: late 20s, Black British, shoulder-length box braids tied half up, small gold hoops, a long camel wool coat open over a black turtleneck, a leather tote on her RIGHT shoulder.
FACE LOCK: neither face ever changes; they never blend into each other.
CUP LOCK: there is exactly ONE plain white ceramic takeaway cup with a cardboard sleeve; once she takes it, it stays in her hands in EVERY frame until the end; it never duplicates or disappears.
REALISM LOCK: real documentary video, soft cool morning daylight from the window on the RIGHT, warm practical light over the counter, natural skin texture; no studio light, no beauty filter.
PERFORMANCE: 0-2s the barista on the LEFT laughs and slides the cup across the counter toward her with his RIGHT hand. 2-4s the customer on the RIGHT takes the cup in both hands, peers into it, and bursts out laughing, head tipping back; the barista watches, grinning, hands now resting flat on the counter. 4-7s she lifts the cup slightly in a little toast toward him and turns toward the window on the RIGHT, still laughing; he shakes his head, smiling, and wipes the counter with a cloth.
Final frame: side-on two-shot, barista LEFT wiping the counter and smiling, customer RIGHT half-turned to the window, the one white cup in both her hands.
AUDIO: both laugh, her laugh first; café murmur; a cup clinking somewhere; no music.
```

**Why it holds:** each person has their own labeled identity string tied to a side; they differ in five obvious ways; only one acts per beat; the cup is counted ("exactly ONE") and crosses the counter after the seam.
