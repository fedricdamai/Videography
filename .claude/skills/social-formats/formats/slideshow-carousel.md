# Faceless slideshow carousel

**What it is:** a photo-mode post of 6 to 8 slides. Slide 1 is one striking image with a hook on top. Slides 2 to 7 are short, useful tips. One slide in the middle carries the app CTA. The same image, or a small set of images of the same person, comes back on every post with a new hook.

**Why it works:** the image stops the thumb before anyone reads; the hook makes a promise; tips are cheap to make and easy to save; the CTA lands after the viewer already got value, before they swipe away. Posting several times a day lets the feed pick the winning hooks.

**Best for:** apps whose user has a pain they'll try anything for: anxiety and burnout (journaling, meditation, sleep), focus (study, productivity), money (budgeting), fitness, skincare routines.

## The system, built once

| Piece | Decision | Example (journaling app) |
|---|---|---|
| Audience | One sentence | anxious, burnt-out 20-somethings who'll try anything that calms their brain down |
| Promise | What every post gives | one small thing you can do tonight to feel calmer |
| Page persona | Fictional face, or faceless | "Ava": generated, fictional, late 20s; or faceless: hands, journal, window light |
| Image set | 6 to 12 images, one look | the same woman in soft daylight: by a window, in bed with a journal, walking, with tea |
| Text style | One style for every post | lowercase, white with black outline, one yellow highlighted phrase |
| CTA | Says who's talking | `we built a 2-minute journaling app for nights like this. it's in our bio` |
| Bio | Disclosure + help | `AI character · tips, not medical advice · in crisis? call or text your local crisis line` |

## The face (slide 1)

The tweet's advice is "pick a pretty face". Make it a face that belongs to nobody:

1. Build a fictional persona with `scene-prompt/references/character-and-ugc.md` (persona sheet, identity string).
2. Generate the image set from one approved still, editing it into each scene (`scene-prompt/references/stills.md`), so it's the same person every time.
3. Label the page as an AI character; turn on the platform's AI label for realistic AI images.

Or go faceless: the hands-and-objects set reads as personal without being a person.

Image prompt for slide-1 photos (fill from the persona's identity string):

```text
Vertical 9:16 photo, an unposed iPhone back-camera snapshot taken by a friend, eye level, the subject in the lower two thirds of the frame, plain soft background in the top third where text will go.
SUBJECT: [identity string], looking just past the lens with a soft, tired-but-hopeful half smile, no makeup look, hair slightly messy.
WARDROBE: [one outfit from the persona's set, e.g. an oversized grey crewneck sweatshirt, small silver hoops].
SETTING: [one scene, e.g. sitting on a windowsill in a small, plant-filled bedroom, a paper journal open on her knee, a mug of tea beside her on the LEFT, sheer white curtains behind her].
LIGHT: soft overcast daylight from the window on the RIGHT, gentle shadows, calm muted colours.
LOOK: real phone photo, natural skin texture with visible pores, slight grain, true colour, shallow depth of field from the phone's portrait look; no beauty filter, no studio light, no glamour retouch.
REQUIREMENTS: one person only; five fingers on each hand; no text, logos or watermarks; the top third of the frame stays calm and plain.
INTENT: a real, relatable moment a friend would snap, the face you'd stop scrolling for because she looks like she understands.
```

## The slide map

| Slide | Job | Rules |
|---|---|---|
| 1 | Hook | The face or hero image + the hook line, top of the safe band. Under 12 words. One highlighted phrase. |
| 2 | Tip 1 | The easiest, most surprising tip. Number + the action in under 10 words + one line of why. |
| 3 | Tip 2 | Same format. |
| 4 | **CTA** | Honest app line. Same visual style as the tips so it doesn't read as an ad. Product shot or screen optional. |
| 5 | Tip 3 | Same format. |
| 6 | Tip 4 | Same format. |
| 7 | Tip 5 | The most practical one. |
| 8 | Close | `save this for the next bad night` or `follow for one calm thing a day`. |

Tips use the same image set (blurred or dimmed) or plain warm backgrounds. One idea per slide.

## Tip rules

- **Sourced and gentle:** from national health services and major psychological associations. Sleep, light, movement, breathing, writing, people.
- **An action, not a feeling:** `write the 3 things looping in your head, then close the notebook` beats `let go of your worries`.
- **No cure, heal or fix claims, no timelines that promise results** (`../references/honesty.md`).

## Example deck, ready for `tools/carousel.mjs`

```json
{
  "size": [1080, 1920],
  "highlight": "#FFE14D",
  "slides": [
    { "image": "assets/ava-window.png", "text": "5 small things that calm my brain\n*when it won't shut up at night*", "style": "outline", "position": "top", "dim": 0.08 },
    { "image": "assets/ava-window.png", "dim": 0.55, "style": "outline", "position": "middle", "text": "1. *brain dump*\nwrite the 3 things looping in your head, then close the notebook" },
    { "image": "assets/ava-tea.png", "dim": 0.55, "style": "outline", "position": "middle", "text": "2. *slow your breathing*\nin for a count of 5, out for 5, for 3 minutes" },
    { "image": "assets/ava-journal.png", "dim": 0.45, "style": "box", "position": "middle", "text": "we built a 2-minute journaling app\nfor exactly these nights\n*it's in our bio*" },
    { "image": "assets/ava-walk.png", "dim": 0.55, "style": "outline", "position": "middle", "text": "3. *daylight first*\n10 minutes outside before you check your phone" },
    { "image": "assets/ava-bed.png", "dim": 0.55, "style": "outline", "position": "middle", "text": "4. *phone in another room*\nbuy a cheap alarm clock. it's worth it" },
    { "image": "assets/ava-window.png", "dim": 0.55, "style": "outline", "position": "middle", "text": "5. *text one person*\nnot to fix anything. just \"hey, rough day\"" },
    { "bg": "#F4EDE4", "style": "plain", "color": "#1C1C1C", "highlight": "#C2410C", "position": "middle", "text": "save this for\nthe next *bad night*\n\ntips, not medical advice" }
  ]
}
```

```bash
node tools/carousel.mjs examples/<project>/decks/post-001.json examples/<project>/out/post-001
```

The tips above follow common public-health advice for stress and sleep; check each against your source before posting. Render the deck again at `"size": [1080, 1350]` for Instagram.

## Making it a machine

- **One deck file per post.** Copy the last winner, change the hook (and only the hook, while testing hooks).
- **A hook bank of 50** from `../references/hooks.md` before the first post.
- **A tip bank of 40**, sourced, so slides 2 to 7 are assembled, not written.
- **3 posts a day** in fixed slots; log every post (`../references/testing.md`).

## Checklist

- [ ] Face is fictional and labeled, or permissioned, or the deck is faceless
- [ ] Hook under 12 words, one highlighted phrase, inside the safe band
- [ ] Tips are actions, sourced, with no cure or guarantee claims
- [ ] CTA says who's talking; bio has disclosure and help line
- [ ] Every PNG looked at on a phone-sized view
