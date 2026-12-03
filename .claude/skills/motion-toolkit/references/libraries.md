# Library cards

**Verified** means checked on 2026-12-03: the repo page, a live search, or a test run here. Star counts move; licenses rarely do, but re-check before shipping commercial work. Repos named in the source post as truncated links were matched to their full names here.

## Draw

### Rough.js
- **Repo:** github.com/rough-stuff/rough
- **What:** draws lines, rectangles, ellipses, polygons, arcs and SVG paths so they look sketched by hand, to SVG or canvas.
- **License:** MIT (verified: v4.6.6 installed and tested here).
- **Lane:** Adapter.
- **Seek rule (tested):** pass a `seed`. With the same seed the strokes are identical every time; **without one, every call redraws differently**, so an export flickers at random. For a deliberate hand-drawn "boil", change the seed on a schedule from time: `seed = 1 + Math.floor(t * 12)` boils on twos at 24 fps.
- **Best for:** caption boxes, underlines, arrows, circles around details, frames, chart sketches, title cards.
- **Traps:** a seed that changes every frame looks like noise, not boil; `roughness` above 2 reads as messy.

### anidoodle
- **Repo:** github.com/alexgreensh/anidoodle
- **What:** a Claude Code plugin and art engine for hand-drawn illustrations, self-drawing films, loops and interactive pieces, in about 32 styles (sources vary). It says renders are identical every time. TypeScript.
- **License:** Apache-2.0 (verified via search listings, not the repo page).
- **Lane:** Pre-rendered clip (its own render), or port its SVG output to GSAP.
- **Best for:** whole self-drawing sequences and doodle loops.
- **Traps:** it's an agent plugin: review before installing; its README says not to download sound packs without asking.

### line-art-animation
- **Repo:** github.com/JDhruv14/line-art-animation
- **What:** an agent skill for animated line-art components in SVG and TypeScript: thin ink figures that walk, run, cycle and react; scenes with wind, lit windows and day-to-night; optional video export.
- **License:** not confirmed (only the SKILL.md was found). Check before use.
- **Lane:** Pre-rendered clip, or port the SVG and drive it from the GSAP timeline.
- **Best for:** ink inserts in story shorts, explainer scenes.

## Move

### GSAP
- **Repo:** github.com/greensock/GSAP
- **What:** the animation engine HyperFrames uses.
- **License:** the Standard "No Charge" GSAP License (since 2025-04-30): free, commercial use included, all former bonus plugins (SplitText, MorphSVG and others) included. **Not MIT.** It's a "Prohibited Use" only in tools that let people build visual animations without code and compete with Webflow's visual animation builder; AI-generated GSAP code is explicitly fine (verified on gsap.com/licensing).
- **Lane:** Native.
- **Facts that bite:** `hyperframes/references/runtimes.md`.

### anime.js
- **Repo:** github.com/juliangarnier/anime
- **What:** a lightweight motion engine.
- **License:** MIT (not re-checked).
- **Lane:** Adapter, built in for v4: `autoplay: false`, push to `window.__hfAnime`, randomness from `anime.createSeededRandom`.
- **Best for:** porting existing anime.js work. For new work, GSAP is the house engine.

### Lottie
- **Repo:** github.com/airbnb/lottie-web (and LottieFiles' dotLottie)
- **What:** plays After Effects animations exported as JSON.
- **License:** MIT (not re-checked).
- **Lane:** Adapter, built in: `autoplay: false`, set `loop`, push to `window.__hfLottie`; dotLottie setup in `runtimes.md`.
- **Best for:** icons, characters and UI motion designers already made in After Effects.

### sakuga-vfx
- **Repo:** github.com/finktheartist/sakuga-vfx
- **What:** **twelve ordinary UI controls that react like anime** (impact frames, speed lines, hit sparks on buttons and toggles), about 1.4k stars. Not a one-click video effect. Same author has rubber-hose-ui, cockpit-ui, pixel-worlds and other themed control sets.
- **License:** MIT (verified on the profile page).
- **Lane:** Adapter by porting: the controls react to clicks in real time, so lift the effect's drawing code and fire it at timeline times from GSAP (`recipes.md#port-interactive`).
- **Best for:** product demos in `/stageshow` where a tap should land with anime energy.

## Glow and simulate

### WebGL Fluid Simulation
- **Repo:** github.com/PavelDoGreat/WebGL-Fluid-Simulation
- **What:** real-time smoke and liquid-ink fluid in WebGL.
- **License:** MIT (not re-checked).
- **Lane:** **Pre-rendered clip** is the easy path: it runs on `requestAnimationFrame` with random splats, so it isn't seek-safe as shipped. Record it at a fixed timestep with seeded splats, then place the MP4. A **stepped fork** (replace its loop with `step(dt)`, seed its splats) can run live (`recipes.md#stepped-sim`).
- **Best for:** abstract backgrounds, ink transitions, a moving plate under type.

### three.quarks
- **Repo:** github.com/Alchemist0823/three.quarks
- **What:** a particle and VFX system for three.js (fire, sparks, smoke, magic), with WebGPU work in progress; about 1.4k stars.
- **License:** MIT (verified on the repo page).
- **Lane:** Stepped simulation: particles integrate over time, so step at fixed `dt` to the seek time and re-simulate on a backward seek; seed `Math.random` while emitting.
- **Best for:** sparks on a reveal, embers, dust in a 3D scene.

### pixelfx
- **Repo:** github.com/patch-gg/pixelfx
- **What:** 244 pixel-art effects, each a small code module, plus a Claude Code skill for making more; about 10.7k stars. Same author has pixel-splats, anymove and others.
- **License:** MIT (verified on the profile page).
- **Lane:** Adapter, effect by effect: if an effect is a pure function of time and pixels, call it from `hf-seek`; if it keeps state or uses `requestAnimationFrame`, wrap it as a stepped effect or pre-render it.
- **Best for:** retro transitions, dithering, scanlines, pixel dissolves, game-flavored titles.

## Fold, paint and draw in 3D

### papercraft
- **Repo:** github.com/xikhar/papercraft
- **What:** an agent skill (v0.6.0 in one listing) for pop-up papercraft scenes for web, games, animation and video, using Canvas, SVG and CSS templates; scripts need Python 3 with numpy and Pillow. Not for real folding instructions.
- **License:** not confirmed. Check before use.
- **Lane:** Pre-rendered clip, or adapt its canvas templates through `hf-seek`.
- **Best for:** pop-up title cards, storybook worlds, product "unfold" reveals.

### huashu-art-motion
- **Repo:** github.com/alchaincyf/huashu-art-motion
- **What:** an agent skill that turns a written brief into an animation drawn in code: about 35 art styles (counts vary by source), several explainer structures, character sprites and a motion-review step. Local rendering needs uv, FFmpeg and Playwright.
- **License:** MIT (per listings; not verified on the repo page).
- **Lane:** Pre-rendered clip.
- **Best for:** painterly explainers and moving-painting inserts.
- **Traps:** some style cards name famous studios; describe the technique instead (`/scene-prompt` rule).

### Zdog
- **Repo:** github.com/metafizzy/zdog
- **What:** a small pseudo-3D engine for flat, round, designer-friendly 3D illustrations on canvas or SVG.
- **License:** MIT (not re-checked).
- **Lane:** Adapter: set rotation and positions from `t` in `hf-seek`, then `updateRenderGraph()`; never `animate()` with `requestAnimationFrame`.
- **Best for:** spinning hero icons, toy-like objects, simple characters.

### p5.js
- **Repo:** github.com/processing/p5.js
- **What:** creative coding: generative drawing, noise, patterns.
- **License:** LGPL-2.1 (not re-checked): fine to use; changes to p5 itself must stay under LGPL.
- **Lane:** Adapter: instance mode, `noLoop()`, `randomSeed` and `noiseSeed` fixed, draw from `t` and call `redraw()` in `hf-seek`.
- **Best for:** generative loops, flow fields, pattern backgrounds.

## Engines for code-made video

### Motion Canvas
- **Repo:** github.com/motion-canvas/motion-canvas
- **What:** a TypeScript engine for programmatic explainer videos with an editor.
- **License:** MIT (not re-checked).
- **Lane:** simple scenes port natively (`/remotion-to-hyperframes`); complex ones pre-render to MP4.

### Manim (Community)
- **Repo:** github.com/ManimCommunity/manim
- **What:** the Python engine for math animation in the style popularized by 3Blue1Brown.
- **License:** MIT (not re-checked).
- **Lane:** Pre-rendered clip: render MP4 (transparent `.mov` or PNG frames for overlays), then place it. LaTeX is a heavy install; plain `Text` avoids it.
- **Best for:** equations, graphs, geometry, any number that moves.
