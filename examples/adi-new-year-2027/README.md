# ADI Happy New Year 2027, v2

This is v1 with the 2028, 2029, 2030 timeline and the "one billion" lines removed.

- 0 to 3.0 s: v1's opening, unchanged (2026 rolls to 2027).
- 3.0 s: a seamless cut. v1's 2027 (same pixels, at scale 0.8135) glides up into the headline spot. v1's chevron lines continue as vectors along their measured path and sweep off at 5.75 s.
- End card: "Happy new year" over 2027, with "From the ADI Foundation team" as the subline, then the orange bar and the ADI logo.
- Music: v1's own track. Its sound effects stay only where something happens: the typing ticks at 4.03 s ("Happy new year") and 4.40 + 4.88 s (the subline). The ticks at 6.55-6.92 s and 8.75-9.62 s, left over from v1's timeline and type-on lines, are healed out with `tools/heal.py` (above 500 Hz only, so the kick and bass are untouched).
- Beats: the headline at 4.25 s, the subline at 5.0 s, the bar at 5.75 s and the logo at 6.25 s, on v1's accents.
- Logo: a soft sparkle (Pixabay, from the HyperFrames SFX library, at -9 dB) peaks at 5.94 s with a star twinkle on the diamond.
- The hold, on the music's accents: bokeh drifts up on the right from 6.3 s, a warm light sweeps across 2027 at 7.04 s, the chevron motif returns on the right at 8.5 s, and a glint runs along the bar at 10.25 s.
- Type: the headline and the subline are set in Barlow Condensed 500. Both are variables (`headline`, `subline`).
- 1920x1080, 25 fps, 12.84 s.

The assets taken from v1 (the intro clip, background plate, 2027 cut-out and logo) and the cleaned music stay out of git. To rebuild them (the script also cleans the music):
`tools/prep-assets.sh "<v1.mp4>"`, then `npx hyperframes render --quality delivery`.
