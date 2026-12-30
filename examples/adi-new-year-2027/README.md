# ADI Happy New Year 2027, v2

This is v1 with the 2028, 2029, 2030 timeline and the "one billion" lines removed.

- 0 to 3.0 s: v1's opening, unchanged (2026 rolls to 2027).
- 3.0 s: a seamless cut. v1's 2027 (same pixels, at scale 0.8135) glides up into the headline spot. v1's chevron lines continue as vectors along their measured path and sweep off at 5.75 s.
- End card: "Happy new year" over 2027, with "From the ADI Foundation team" as the subline, then the orange bar and the ADI logo.
- Beats: the headline at 4.25 s, the subline at 5.0 s, the bar at 5.75 s and the logo at 6.25 s. Each lands on an accent in v1's music.
- Type: the headline and the subline are set in Barlow Condensed 500. Both are variables (`headline`, `subline`).
- 1920x1080, 25 fps, 12.84 s, with v1's music untouched.

The assets taken from v1 (the intro clip, music, background plate, 2027 cut-out and logo) stay out of git. To rebuild them:
`tools/prep-assets.sh "<v1.mp4>"`, then `npx hyperframes render --quality delivery`.
