# FS8 video 19, version B: "The edit learns control"

Same client VO, new look. Blueprint and cut list: `BLUEPRINT.md`.

Build (sources not in git: raw clips from the client's Drive folder, the new-VO WhatsApp export):
1. `python3 build-shots.py <raw dir> <work dir> <picture.mp4>`: 25 shots cut on the VO; punch-ins in the first third, 0.6x interpolated slow motion in the last third, sofa ending at 0.78x.
2. `python3 build-sound.py <new_vo.mp4> <sound.wav>`: VO plus synthesized SFX (thumps on the fast cuts, riser into the ring, word-slot ticks, whoosh into slow motion, silent void, chime on the neon).
3. Mux into `assets/footage-b.mp4`, `python3 build-captions.py`, then lint, check and render.
4. Loudness: two-pass loudnorm to -14 LUFS, true peak -1 dB, on the render.

Measured (tools/flow_report.py): median shot 1.27s, cuts/s by third 0.8 / 0.8 / 0.32, -14.0 LUFS.
