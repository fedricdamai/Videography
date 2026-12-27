# Review: ADI New Year 2027, v3

Render: `renders/adi-new-year-2027-v3.mp4` (git-ignored). 1920x1080, 30 fps, 10.0s, -13.5 LUFS.

## Measured (`tools/flow_report.py`)

- 0 hard cuts: one continuous camera move by design (the gather is the transition; the morph-film rule applies).
- Energy by third: -6.5, -1.4, -9.4 dB. A drop with the calm last third the brief asked for.
- The report flags "median shot 10s is slow" and "no near-silence". Both are expected for a one-move greeting with no voice.

## Fresh critic, draft v2 (reviewer that didn't build it), and what changed

| Problem | Fix in v3 |
| --- | --- |
| The gather read as a firework: radial streaks from one point, 2.8 to 3.8s | Trails removed; each ember starts its pull at its own moment (2.2 to 4.0s) and rises on a curved path from a field near the symbol. No radial spray |
| The symbol changed colour: particles blew out to magenta and yellow, then crossfaded to the glass | Particles take the exact kit colour of their target spot only once inside the outline, and dim as they pack. Glass uses the same raw sRGB stops, not tone mapped |
| The glass looked like matte plastic with a side wall showing (read as a slight yaw) | The symbol now faces the camera ray, so no side wall shows. Shader glass: exact kit gradient, bright fresnel rim, one sheen at 4.35s |
| Subline about 28px tall | 4.4cqh (about 48px), lower and with more room |
| Opened on near-black | The field is pre-rolled 2.5s and fully there at frame 0 |
| The wipe briefly read "AI" | The wordmark fades up whole |

## Checks

- `hyperframes lint`: 0 errors, 0 warnings. `hyperframes check`: ok (one harmless SwiftShader warning).
- Watched the exported MP4: 12 frames, a 200% crop of the symbol at 8s. Spelling: HAPPY NEW YEAR 2027, ADI, "From all of us at ADI." all correct.
- Brand Never list: no fireworks, confetti or glitch; the symbol is never rotated or recoloured; no skyline.

## Still open

- Fonts are stand-ins (Oswald, Inter). Swap in licensed Staff before delivery.
- The 4:5 still (8s) needs its own layout: the headline is wider than a 4:5 crop.
- A stylised use of the mark (3D glass) goes to the ADI brand team before publishing.
