# AI creator and UGC-style videos

**What it is:** a fictional AI person who talks to camera, as a recurring host for a brand or a page: a 10 to 15 s "yapping" take per idea, or several stitched into a longer demo.

The full workflow already lives in `/scene-prompt`:

- **Building the character:** `scene-prompt/references/character-and-ugc.md` (mood board in words, persona sheet, character still, reference set; works with Arcads, any talking-video model, or this repo's `media-use`)
- **The talking video prompt:** `scene-prompt/references/scenarios/14-creator-talking.md` (the `{image1}` / `{script}` template, behavioral performance, voice, requirements and intent)

## As a format

| Piece | Decision |
|---|---|
| Character | One persona per page, never changed; reference set approved |
| Home base | One setting, one camera habit; changes only for a special episode |
| Episode shapes | Demo ("watch this"), answer ("you asked how..."), reaction ("okay this is wild"), quick tip |
| Script | 32 to 38 words per 15 s take; shows, explains or reacts |
| Edit | Hook text in the first second, captions, product B-roll on the nouns, end card (`/hyperframes`) |
| Cadence | 1 to 2 a day once the character is stable |

## The lines it never crosses

From `../references/honesty.md`: the persona never claims to be a customer, never reports time used or personal results, carries the platform's AI label, and the bio says it's an AI character.

## Checklist

- [ ] Persona is fictional; no real person's photo used as reference
- [ ] Script shows, explains or reacts; no testimonial claims
- [ ] AI label on; bio discloses
- [ ] Hook text and captions built in code, inside the safe band
