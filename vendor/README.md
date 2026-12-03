# vendor/

Our own copies of the outside animation code in `/motion-toolkit`. Nothing here loads from someone else's repo or CDN at render time. If an upstream repo is deleted, the copy here still works. If upstream is hijacked and pushes malware, nothing changes here until someone reviews the update and re-locks it.

## What's here

| Path | What | Pinned to |
|---|---|---|
| `js/roughjs@4.6.6` | Rough.js | npm release |
| `js/zdog@1.1.3` | Zdog | npm release |
| `js/p5@1.11.13` | p5.js (1.x on purpose: 2.x fetches a translations file from a CDN at load) | npm release |
| `js/animejs@4.5.0` | anime.js v4 (the version the HyperFrames adapter expects; v5 exists) | npm release |
| `js/gsap@3.14.2` | GSAP core + CustomEase, Flip, SplitText, DrawSVG, MorphSVG, MotionPath, ScrambleText, Text | npm release, the version our examples already use |
| `js/lottie-web@5.13.0` | Lottie player | npm release |
| `js/three@0.187.0` | three.js ES modules (`three.module.js` imports `three.core.js`) | npm release |
| `js/three.quarks@0.18.0`, `js/quarks.core@0.18.0` | three.quarks particles and its core | npm release |
| `repos/anidoodle@4ae27d2c281f` | anidoodle agent skill and engine | git commit |
| `repos/line-art-animation@f9be468823ce` | line-art-animation skill and kit | git commit |
| `repos/sakuga-vfx@58e1fae697fd` | sakuga-vfx controls and skill | git commit |
| `repos/papercraft@30e9aaff8aa2` | papercraft skill | git commit |
| `repos/huashu-art-motion@9febcecee7e1` | huashu-art-motion skill | git commit |
| `repos/pixelfx@5294518ce7c7` | pixelfx effects and skill | git commit |
| `repos/webgl-fluid@a2d292931f19` | WebGL Fluid Simulation | git commit |

`lock.json` records each package's source, exact version or full commit, license, npm's own integrity hash where there is one, what was removed, and a SHA-256 for every file.

**Not vendored, pinned instead:** Manim and Motion Canvas are full engines with large dependency trees. Install exact versions in the project that uses them: `manim==0.22.1` (wheel SHA-256 `797ee45a3c722a9da428bda9f11cd996ba951af5303b609dfb790352c56a46ea`; use `pip install --require-hashes` with a requirements file) and `@motion-canvas/core@3.17.2` with a committed lockfile. Published PyPI and npm versions can't be silently replaced.

## Rules

1. **Verify before use.** `node tools/vendor.mjs verify`. Exit 1 means something changed: don't use it until a person has looked.
2. **Copy into the project, never link out.** A HyperFrames project copies the file it needs into its own `lib/` folder and loads it locally. No `https://` script tags for libraries. Our older examples still load GSAP from jsDelivr and cdnjs; switch them to `vendor/js/gsap@3.14.2/` when they're next touched.
3. **The agent skills in `repos/` are inactive.** Claude Code only loads skills from `.claude/skills/`. To use one, read its SKILL.md and scripts first, then copy the skill folder into `.claude/skills/`. Don't run its `npm install` without reading `package.json` first, and always pass `--ignore-scripts`.
4. **Updating is a review, not a pull.** Fetch the new release or commit somewhere outside the repo. Diff it against the old copy, read what changed, and scan it for new network calls, `child_process`, `eval` and install scripts. Then replace the folder (new name with the new version), update `lock.json` metadata and run `node tools/vendor.mjs lock`. Commit the update on its own.
5. **Keep licenses.** Every folder keeps its LICENSE (and NOTICE for anidoodle and pixelfx). GSAP isn't MIT: see `lock.json`. p5 is LGPL-2.1.

## Review notes (2026-12-03)

Scanned every repo snapshot for network calls, command execution, `eval`, install hooks and obfuscated code:

- **No install hooks.** No `postinstall` scripts, and no Claude Code hooks in any plugin manifest.
- **Command execution** is limited to launching ffmpeg, ffprobe, Node and a local Chrome for rendering and screenshots.
- **Network:**
  - papercraft only talks to its own `127.0.0.1` capture server.
  - huashu-art-motion's `analyze/fetch_reference.py` searches Wikimedia Commons, but only when run.
  - huashu-art-motion's `koubo.py` sends text and voice samples to ByteDance's voice-cloning API, but only when run with an API key. Don't use it: cloning a real person's voice needs their written permission, same as the CLAUDE.md likeness rule.
  - line-art-animation ships an MCP server (`.mcp.json`) that runs locally with Node.
- **Removed:** demo GIFs and videos, a duplicate plugin copy (anidoodle), and huashu-art-motion's `reference_films/rick_morty`, which imitates a TV show (the describe-technique rule).
- **Seek test** (Chromium, vendored files): Rough.js, Zdog and p5 1.11.13 drew identical output when seeked to the same time twice and different output at a different time, with no network requests.
