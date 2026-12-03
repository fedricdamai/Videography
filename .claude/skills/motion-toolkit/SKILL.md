---
name: motion-toolkit
description: Pick and wire outside animation libraries and agent skills into HyperFrames videos - hand-drawn lines (Rough.js), self-drawing doodles (anidoodle), ink characters (line-art-animation), anime-style UI hits (sakuga-vfx), pop-up paper scenes (papercraft), painterly explainers (huashu-art-motion), pixel effects (pixelfx), fluid smoke and ink (WebGL Fluid), particles (three.quarks), generative sketches (p5.js), flat 3D (Zdog), motion engines (anime.js, GSAP), After Effects exports (Lottie), and code-video engines (Motion Canvas, Manim). Says which lane each takes (native, adapter, stepped simulation, or pre-rendered clip), the license and what was verified, and the seek-safe recipe so renders never flicker. Use whenever someone wants a hand-drawn, sketchy, ink, anime, paper, pixel, painterly, fluid, particle, 3D-illustration or math-animation look, names one of these libraries, shares a list of animation repos, or asks how to use an outside animation library or skill with HyperFrames.
---

# Motion toolkit

Sixteen outside tools, sorted by how they fit a HyperFrames render. HyperFrames renders frame by frame by **seeking**: every frame is drawn from timeline time alone, never from the previous frame, never from a clock or `requestAnimationFrame`, never from unseeded randomness (`hyperframes/references/runtimes.md`). A library that breaks that rule flickers, drifts or freezes in the export even when the preview looks perfect.

Pipeline, in the source post's words and this repo's tools: **sketch** (`/creative-director`, `/scene-prompt`) **→ style** (pick from this toolkit) **→ motion** (`/hyperframes` timeline) **→ polish** (`/media-use` grade and sound) **→ export** (lint, check, render, watch the MP4).

## Before reaching for a library

1. **Check the registry first.** `npx hyperframes catalog` has about 450 ready blocks (grain, glitch, particles, transitions, kinetic type). An installed block is already seek-safe (`/hyperframes-registry`).
2. **Then GSAP and CSS** inside HyperFrames. Most motion needs nothing else.
3. **Only then** a library below, for a look the first two can't make.

## The four lanes

| Lane | What it means | Libraries |
|---|---|---|
| **Native** | HyperFrames' own engine | GSAP, CSS keyframes, WAAPI |
| **Adapter** | A built-in hook, or the `hf-seek` protocol drawing from `e.detail.time` | anime.js v4, Lottie, Rough.js, Zdog, p5.js, pixelfx effects, Three.js |
| **Stepped simulation** | Stateful physics stepped at a fixed `dt` up to the seek time, re-simulated on a backward seek | three.quarks, WebGL Fluid (needs a fork) |
| **Pre-rendered clip** | Render with its own engine to MP4 or PNG frames, then place as media | Manim, Motion Canvas (complex), anidoodle, line-art-animation, papercraft, huashu-art-motion, WebGL Fluid (easy path) |

When in doubt, pre-render: it always works, it just can't be re-timed inside HyperFrames.

## Quick picker

| You want | Use | Lane | Recipe |
|---|---|---|---|
| Any shape looking hand-drawn, boiling on twos | Rough.js | Adapter | `references/recipes.md#roughjs` |
| A drawing that sketches itself | Rough.js or SVG paths + GSAP `strokeDashoffset`; anidoodle for whole films | Adapter / Clip | `#draw-on` |
| Ink characters that walk and react | line-art-animation | Clip | `references/libraries.md` |
| Anime hit sparks, speed lines on UI | sakuga-vfx, re-timed in GSAP | Adapter (port) | `#port-interactive` |
| Pop-up paper title cards and scenes | papercraft | Clip | `references/libraries.md` |
| A painting or illustrated explainer that moves | huashu-art-motion | Clip | `references/libraries.md` |
| Retro pixel transitions and effects | pixelfx | Adapter | `#canvas-effect` |
| Smoke, liquid ink | WebGL Fluid | Clip (or stepped fork) | `#stepped-sim` |
| Sparks, embers, magic dust in 3D | three.quarks | Stepped | `#stepped-sim` |
| Generative patterns, noise fields | p5.js | Adapter | `#p5` |
| Flat-shaded 3D illustration (an icon, a toy) | Zdog | Adapter | `#zdog` |
| Existing anime.js code | anime.js v4 | Adapter | `runtimes.md` |
| After Effects animation | Lottie | Adapter | `runtimes.md` (dotLottie setup) |
| Math, graphs, equations | Manim | Clip | `#manim` |
| Code-built explainer scenes | Motion Canvas | Clip, or port simple ones | `/remotion-to-hyperframes` |

## Where they help this repo's formats

| Format | Tool |
|---|---|
| Storybook-cartoon shorts (`/social-formats`) | Rough.js boxes and underlines for captions and title cards; line-art-animation for ink inserts; one GSAP sparkle on gold |
| Listicle explainers | Manim for any math, Rough.js arrows and circles to annotate stills |
| Hook over B-roll | WebGL Fluid or p5 noise loops as a pre-rendered moving background with an empty zone |
| Hands-only and product demos | sakuga-vfx-style hit effects on UI taps, ported into `/stageshow` |
| Launch films | Zdog hero objects, three.quarks sparks on a reveal, papercraft pop-up worlds |

## Our own copies

Every tool here has a reviewed, pinned copy in `vendor/` (Manim and Motion Canvas are pinned by version). Use those, never the upstream repo or a CDN, so a deleted or hijacked upstream can't break or infect a render. Run `node tools/vendor.mjs verify` before copying a file into a project's `lib/`. How to update: `vendor/README.md`.

## Rules for agent skills from outside

anidoodle, line-art-animation, papercraft, huashu-art-motion and pixelfx ship as agent skills: instructions plus scripts that run on this machine. Their vendored copies in `vendor/repos/` are inactive.

- **Read SKILL.md and every script before activating one** (copying it into `.claude/skills/`). They run code and can tell the agent what to do.
- **Pin a commit**, not a branch, so a later push can't change what runs. The vendored copies already are.
- **Their style cards follow the same rule as `/scene-prompt`:** describe technique, never imitate a named studio or living artist, even if a card offers one.
- **Credit and keep licenses** (MIT, or Apache-2.0 for anidoodle; keep the license file, and NOTICE where there is one, with any copied code).

## References

- `references/libraries.md`: one card per tool (what it really is, license, verified status, lane, how to drive it, best use, traps)
- `references/recipes.md`: seek-safe code for each lane
