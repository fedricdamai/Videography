# Voiceover listicle explainer

**What it is:** 30 to 60 s, a narrator counts through 5 to 7 items (`5 things your phone does when you're asleep`), each with a picture or clip and a big number on screen, word-by-word captions throughout.

**Why it works:** the number in the hook promises a finish line, so people stay to see the last item; each item is a small payoff; it's easy to save and share.

**Best for:** facts, tips, comparisons, "things you didn't know", product features framed as a list.

## Structure (45 s, 5 items)

| Seconds | Beat | Rules |
|---|---|---|
| 0 to 3 | Hook | The number and the promise, spoken and on screen. Start on a striking visual for item 1, not a title card. |
| 3 to 10 | Item 1 | The most surprising item first, not the weakest. |
| 10 to 17 | Item 2 | |
| 17 to 24 | Item 3 | A pattern break: a different framing or a sound beat. |
| 24 to 31 | Item 4 | |
| 31 to 41 | Item 5 | The best one, held longest; tease it in the hook ("number 5 is the creepy one"). |
| 41 to 45 | Close | One line that loops back to the hook, or a CTA. |

Script at about 3 words per second: 45 s holds about 130 words. Every item: the claim in one sentence, the "so what" in one sentence.

## Visuals

Pick one source of pictures and keep it for the whole video:

- **Generated stills in one look**, animated as living stills (`scene-prompt` scenario 15). One look bible, as in `faceless-story-cartoon.md`.
- **Generated or filmed B-roll clips** (scenarios 4, 5, 6).
- **Built in code** when the item is a number, a chart or a UI (`/hyperframes`, `/stageshow`).

The item number is type in code (`/kinetic-type`): big, the same position for every item, in the safe band.

## Build

1. VO first; time every word with `npx hyperframes transcribe`.
2. One visual per sentence; cut on sentence starts.
3. Number card for each item, captions 3 to 5 words per group.
4. One sound beat per item change.
5. Lint, check, render, watch the MP4, measure with `tools/flow_report.py`.

## Checklist

- [ ] Every fact checked, with a source and date where it's a stat
- [ ] Strongest item first, best item last, teased in the hook
- [ ] One visual source and look for the whole video
- [ ] Numbers and captions in code, inside the safe band
