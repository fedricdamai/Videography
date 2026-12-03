# Videography

Launch films and product videos, built as code.

- Before planning any video, use `/creative-director`: fill the blueprint first (goal → spine, audience → world, beats → moves), then idea, flow, shots. Never combine styles. Evidence lives in `docs/decision-logic.md`, `docs/launch-video-formula.md`, `docs/creative-thinking.md`, `docs/visual-grammar.md` and `docs/creative-playbook.md`.
- Measure every draft with `tools/flow_report.py` and compare it to the references.
- Use `/scene-prompt` before generating any footage or animation with an AI video model: pick the scenario, fill the scene brief, plan the seams, then write one locked prompt per generation. Text, UI and logos are built in code, not generated.
- Use `/social-formats` for repeatable social content (slideshow carousels, faceless story shorts, hook-over-B-roll, hands-only demos, listicles, AI creators): audience and promise, hook bank, structure, build, testing plan. Render carousel slides with `tools/carousel.mjs`.
- Use `/hyperframes` for any video work (compose, animate, render). Use `/stageshow` for product UI, phone screens, dashboards and cursor walkthroughs.
- Use `/motion-toolkit` before adding any outside animation library or agent skill (Rough.js, Zdog, p5, three.quarks, WebGL Fluid, pixelfx, Lottie, Manim and others): check the registry first, pick the lane, follow the seek-safe recipe, and always seed randomness.
- Outside code comes only from `vendor/` (pinned, reviewed, hashed): run `node tools/vendor.mjs verify` before use, copy files into the project's `lib/`, never load libraries from a CDN or upstream repo. Updates follow `vendor/README.md`.
- Run `npx hyperframes lint` and `npx hyperframes check` before every render. Watch the exported MP4, not just the preview.
- Renders and source footage stay out of git (see `.gitignore`).
- Never use a real person's likeness without written permission.
