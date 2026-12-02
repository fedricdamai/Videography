# Platform specs

Specs change. Check the platform's help pages before a big batch. These are the working defaults this repo builds to.

## Video

- **Canvas:** 1080x1920, 9:16, 30 fps for TikTok, Reels and Shorts.
- **Safe band** (from `hyperframes/references/types/vertical.md`): every word and the subject stay between 288 and 1248 px down and 120 to 888 px across, narrowing to 780 px wide below 840 px, where TikTok's action rail widens. `npx hyperframes check` warns on `outside_safe_zone`; `--safe-zone tiktok`, `reels` or `shorts` checks one app.
- **Captions** sit at the bottom of the safe band, bottom edge no lower than y 1248 (`hyperframes/references/captions.md`), never over a face.

## Slides

- **TikTok photo mode:** build at 1080x1920, so the same safe band applies.
- **Instagram carousel:** 1080x1350 (4:5) fills the feed best; text in the middle 80%.
- **One deck, two sizes:** render the deck twice with `tools/carousel.mjs` (change `size`); the tool scales its safe band.
- **Text size:** at least 40 px on a 1080-wide slide; the tool's floor.

## Lengths that suit each format

| Format | Length |
|---|---|
| Slideshow | 6 to 8 slides |
| Hook over B-roll | 5 to 9 s, one take, loops |
| Hands-only demo | 15 to 30 s |
| Listicle explainer | 30 to 60 s |
| Story short | 60 to 90 s (10 s test cut first) |
| AI creator | 10 to 15 s per take |
