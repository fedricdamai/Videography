# Posting and testing

The feed is the focus group. Post often, change one thing at a time, keep a log, and let the numbers pick.

## Cadence

- **Slideshows and hook-over-B-roll:** up to 3 a day once the system exists. Each post is cheap, so volume is the strategy.
- **Story shorts and explainers:** 3 to 7 a week. Each is expensive, so the script and hook get tested before the build (pitch 5 ideas, build the best 1).
- **Same time slots** every day for the first two weeks, so time isn't a variable.

## Controlled tests

Change one variable per post and keep the rest fixed:

| Test | Fixed | Changes |
|---|---|---|
| Hook line | Image, slides, CTA | Slide 1 text |
| Hook image | Hook line, slides | Slide 1 image |
| Structure | Hook | Number of slides, CTA position |
| Story | Look, length, voice | The story |
| Length | Story, look | 45 s vs 75 s cut of the same piece |

## The log

One row per post, in a spreadsheet or `examples/<project>/log.csv`:

`date, time, format, hook_structure, hook_text, image_id, slides, cta_slide, views_24h, views_7d, likes, saves, shares, comments, profile_visits, link_clicks_or_installs, notes`

**Saves and shares** say the content was worth keeping; **profile visits and installs** say the page and CTA worked. Views alone say the hook worked.

## Kill and scale

- After 7 days, compare each post to the page's **median** views.
- **Under the median twice with the same hook structure:** retire the structure.
- **3x the median or more:** write 10 more hooks in that structure, post them over the next week, and test it with a second image.
- **High views, low saves:** the hook over-promises or the slides under-deliver. Fix the content, not the hook.
- **High saves, low installs:** the CTA slide is weak or too late. Move it or rewrite it.
- **Ten posts in a row under the median:** the format or the audience is wrong. Go back to the one-line audience and promise.
