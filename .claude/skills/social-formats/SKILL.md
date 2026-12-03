---
name: social-formats
description: Plan and produce repeatable social content formats for TikTok, Reels and Shorts, end to end - who it's for, the hook bank, the slide or second-by-second structure, the assets and prompts, the build, and the posting and testing plan. Formats - faceless slideshow carousels (one face or image, a new hook every post, tips with an app CTA), faceless storybook-cartoon history and legend shorts (script, character sheet, shot list, stills edited from the sheet, animated stills, timed voiceover and captions), hook-over-B-roll clips, hands-only product demos, voiceover listicle explainers, AI creator and UGC-style videos, and launch films. Use whenever someone shares a viral format, account or "save this prompt" post and wants to copy the format, wants a content engine for an app or brand, asks for a slideshow, carousel, faceless channel, history short, cartoon story, hook ideas, posting plan, or "what's working on TikTok", or wants an existing format made more complete.
---

# Social formats

A format is a machine: the same structure, a new input every post, and the feed picks the winners. Copy the machine, never the content. Every format here says what the viewer gets, why it spreads, the exact structure, how to make each asset, what to test, and where the honesty lines are.

Shot-level prompting lives in `/scene-prompt`. This skill decides **what** to post and **how the format works**; `/scene-prompt` writes the prompts for anything generated. Launch films live in `/creative-director`.

## Formats

| Format | File | Made of | Best for | Effort per post |
|---|---|---|---|---|
| Faceless slideshow carousel | `formats/slideshow-carousel.md` | 1 image + text per slide, 6 to 8 slides | Apps, self-improvement, wellness, money, study | Minutes once the system exists |
| Storybook-cartoon story short | `formats/faceless-story-cartoon.md` | Script, VO, 25 to 40 animated stills, captions | History, legends, myths, weird true stories | Hours |
| Hook over B-roll | `formats/hook-over-broll.md` | One 5 to 9 s atmospheric clip + one line of text | Relatable "POV" posts, apps, lifestyle | Minutes |
| Hands-only product demo | `formats/hands-only-demo.md` | Hands, the product, close shots, captions | Physical products, gadgets, apps on a phone | An hour |
| Voiceover listicle explainer | `formats/listicle-explainer.md` | VO, 5 to 7 numbered beats, B-roll, captions | Facts, tips, comparisons, "things you didn't know" | An hour or two |
| AI creator / UGC-style | `formats/ai-creator.md` | A fictional AI person talking to camera | Brand demos, series with a recurring host | An hour once the character exists |
| Launch film | `/creative-director` | Brand film, founder launch, manifesto | Launches, raises, big features | Days |

A format that seems to be two formats is two formats. Pick one per account until it works.

## Work in this order

1. **Gate.** `references/honesty.md`: likeness, AI labels, testimonials, health and money claims, copying. Five minutes here saves a takedown.
2. **Who and what promise.** One sentence: `anxious, burnt-out 20-somethings who'll try anything that promises to calm their brain down`. One promise the page keeps every post. The promise must be true; the hook can be bold.
3. **Format.** Pick from the table. Read its file end to end.
4. **Hook bank.** `references/hooks.md`: collect proven hook *structures* from the niche, write 20 of your own per structure, never copy a line.
5. **Structure.** Fill the format's slide map or second map for this post.
6. **Assets.** Generated images and clips through `/scene-prompt` (stills: `scene-prompt/references/stills.md`; a moving still: scenario 15). Slides through `tools/carousel.mjs`. Video through `/hyperframes`, type through `/kinetic-type`, captions per `hyperframes/references/captions.md`.
7. **Check.** The format's checklist. Video: `npx hyperframes lint`, `npx hyperframes check`, render, watch the MP4. Slides: look at every PNG at phone size.
8. **Post and test.** `references/testing.md`: cadence, what changes between posts, what to log, when to kill or double down.

## Output

Deliver: the one-line audience and promise, the format chosen and why, 10 hooks for it, the structure for the first post, every prompt or slide text in full, the build steps, and the test plan for the first two weeks. Save it as `examples/<project>/plan.md`. Generated media stays out of git.

## References

- `references/hooks.md`: hook structures, the swipe-file method, hook-to-slide-1 rules
- `references/testing.md`: cadence, controlled tests, the log, kill and scale rules
- `references/honesty.md`: likeness, AI labels, testimonials, health and money claims, copying
- `references/platform-specs.md`: sizes, safe zones, lengths
- `tools/carousel.mjs` (repo root): renders slides from a JSON deck
- `/motion-toolkit`: hand-drawn boxes and underlines (Rough.js), ink inserts, fluid or noise backgrounds, Manim for math, each with its seek-safe recipe
