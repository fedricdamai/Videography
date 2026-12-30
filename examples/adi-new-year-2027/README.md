# ADI Happy New Year 2027, v2

This is v1 with the 2028, 2029, 2030 timeline and the "one billion" lines removed.

- 0 to 3.0 s: v1's opening, unchanged (2026 rolls to 2027).
- 3.0 s: a seamless cut. v1's 2027 (same pixels, at scale 0.8135) glides up into the headline spot. v1's chevron lines continue as vectors along their measured path and sweep off at 5.75 s.
- End card: "Happy new year" over 2027, with "From the ADI Foundation team" as the subline, then the orange bar and the ADI logo.
- Music: Mixkit "What About Action?" (track 474, Mixkit free music licence), trimmed so its drop lands at 4.25 s, on "Happy new year". This replaces v1's track and its typewriter clicks.
- Beats: the headline lands on the drop at 4.25 s, then the subline (5.24 s), the bar (5.75 s) and the logo (6.25 s) each land on a kick.
- Type: the headline and the subline are set in Barlow Condensed 500. Both are variables (`headline`, `subline`).
- 1920x1080, 25 fps, 12.84 s.

The assets taken from v1 (the intro clip, background plate, 2027 cut-out and logo) and the music file stay out of git. To rebuild them (the script also downloads the music):
`tools/prep-assets.sh "<v1.mp4>"`, then `npx hyperframes render --quality delivery`.
