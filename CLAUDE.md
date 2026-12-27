# Videography

Launch films and product videos, built as code.

- Client work: read `clients/<client>/BRAND.md` first, especially its Never list, and start a project with `tools/new-project.sh <client> <slug>` (see `clients/README.md`). Every client note goes back into that kit with its source.
- Before planning any video, use `/creative-director`: fill the blueprint first (goal → spine, audience → world, beats → moves), then idea, flow, shots. Never combine styles. Evidence lives in `docs/decision-logic.md`, `docs/launch-video-formula.md`, `docs/creative-thinking.md`, `docs/visual-grammar.md`, `docs/creative-playbook.md` and `docs/code-3d-playbook.md`.
- For references, stills and motion tools, see `docs/design-bookmarks.md` (safety-checked; nothing there is installed).
- For 3D or any film drawn in code: fill `.claude/skills/creative-director/templates/visual-brief.md`, then stills, a grey version and a fresh-subagent critique before the long render. Rules in `docs/code-3d-playbook.md`; its repo list is vetted links only, nothing installed.
- Daily shorts for Instagram and TikTok (the "But... So you build..." format and the script, video, queue, post, data loop): `docs/daily-shorts.md`. Nothing posts publicly without the user's go-ahead.
- Measure every draft with `tools/flow_report.py` and compare it to the references.
- Use `/hyperframes` for any video work (compose, animate, render). Use `/stageshow` for product UI, phone screens, dashboards and cursor walkthroughs.
- Run `npx hyperframes lint` and `npx hyperframes check` before every render. Watch the exported MP4, not just the preview.
- Renders and source footage stay out of git (see `.gitignore`).
- Never use a real person's likeness without written permission.
