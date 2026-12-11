# ADI: Merry Christmas 2026

12s greeting: a network of lights connects into a Christmas tree, and the ADI symbol lands on top as the star. Script and shot timing: `SCRIPT.md`.

- `compositions/greeting.html`: the one scene. Layout adapts to 16:9, 9:16 and 4:5 with container queries.
- `index.html`: 16:9 master. `formats/vertical.html` (9:16) and `formats/portrait.html` (4:5 still) mount the same scene.
- `audio/make_audio.py`: writes the original chime track to `assets/audio/chimes.wav`.
- `render-all.sh`: renders every format into `renders/`.

Fonts are not in git. Put `StaffXXXCondensed-Bold.otf`, `Staff-Regular.otf` and `Staff-Medium.otf` from the ADI font kit into `assets/fonts/` before rendering.
