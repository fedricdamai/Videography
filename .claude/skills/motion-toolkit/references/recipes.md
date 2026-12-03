# Seek-safe recipes

Every recipe draws a frame from `t` (seconds) alone. The protocol comes from `hyperframes/references/runtimes.md`: listen for `hf-seek`, draw for `e.detail.time`, set `data-duration` on the root, and never use `requestAnimationFrame`, timers or the clock. Copy the library file from `vendor/` (run `node tools/vendor.mjs verify` first) into the project's `lib/` folder; renders never fetch.

The Rough.js, Zdog and p5 recipes were seek-tested here with the vendored files (2026-12-03): same time, same frame. The other recipes follow the documented protocol but have not been rendered in this repo yet: render one short test and watch the MP4 before building on a recipe.

## Rough.js

Hand-drawn shapes that hold still, or "boil" on twos.

```html
<svg id="sketch" width="1080" height="1920"></svg>
<script src="lib/rough.js"></script>
<script>
  const svg = document.getElementById("sketch");
  const rc = rough.svg(svg);
  const BOIL_FPS = 12; // redraw 12 times a second: on twos at 24 fps
  function renderAt(t) {
    svg.replaceChildren();
    const seed = 1 + Math.floor(t * BOIL_FPS); // never 0: 0 means "random"
    svg.appendChild(rc.rectangle(140, 1060, 800, 180, { seed, roughness: 1.4, stroke: "#2b2118", strokeWidth: 4 }));
    svg.appendChild(rc.ellipse(540, 600, 420, 300, { seed: seed + 1, roughness: 1.2, stroke: "#c2410c", strokeWidth: 5 }));
  }
  window.addEventListener("hf-seek", (e) => renderAt(e.detail.time));
  renderAt(0);
</script>
```

For shapes that never boil, use one fixed seed. A seed that changes every frame reads as noise.

## Draw-on

A line that draws itself: any SVG path, including Rough.js output, driven by GSAP.

```js
const paths = [...document.querySelectorAll("#sketch path")];
paths.forEach((p) => {
  const len = p.getTotalLength();
  tl.fromTo(p, { strokeDasharray: len, strokeDashoffset: len }, { strokeDashoffset: 0, duration: 0.8, ease: "power1.inOut" }, 1.2);
});
```

Build the shapes once with a fixed seed before measuring lengths; measure once, never in `onUpdate`.

## Zdog

```html
<canvas class="zdog" width="1080" height="1080"></canvas>
<script src="lib/zdog.dist.min.js"></script>
<script>
  const illo = new Zdog.Illustration({ element: ".zdog", zoom: 4 });
  new Zdog.Box({ addTo: illo, width: 60, height: 60, depth: 60, stroke: false, color: "#FFE14D", leftFace: "#E0B400", rightFace: "#C99A00", topFace: "#FFF0A0" });
  function renderAt(t) {
    illo.rotate.y = t * 0.8;               // radians per second
    illo.rotate.x = Math.sin(t * 0.6) * 0.3;
    illo.updateRenderGraph();
  }
  window.addEventListener("hf-seek", (e) => renderAt(e.detail.time));
  renderAt(0);
</script>
```

Never call `illo.animate` or a `requestAnimationFrame` loop.

## p5

```js
let T = 0;
const sketch = (s) => {
  s.setup = () => { s.createCanvas(1080, 1920); s.noLoop(); s.randomSeed(7); s.noiseSeed(7); };
  s.draw = () => {
    s.background(12, 14, 40);
    for (let i = 0; i < 400; i++) {
      const x = (i * 137.5) % 1080;
      const y = (s.noise(i * 0.05, T * 0.3) * 1920) % 1920;
      s.circle(x, y, 3);
    }
  };
};
const inst = new p5(sketch, document.getElementById("p5root"));
window.addEventListener("hf-seek", (e) => { T = e.detail.time; inst.redraw(); });
```

Everything random must come from `random()` or `noise()` after the seeds are set, and depend on `T` or an index, never on a frame count.

## Canvas effect

For one effect module (pixelfx and similar) that's a pure function of time: call it with `t`. Check the module first: if it reads `performance.now()`, keeps particles, or calls `requestAnimationFrame`, use the stepped pattern below or pre-render it.

```js
window.addEventListener("hf-seek", (e) => {
  const t = e.detail.time;
  effect.render(ctx, { time: t, progress: Math.min(1, Math.max(0, (t - 2.0) / 0.6)) });
});
```

`effect.render` stands for whatever the module exposes; read its code for the real call.

## Stepped sim

For physics that integrates (particles, fluid): fixed `dt`, seeded randomness, re-simulate from zero on a backward seek. Renders seek forward, so each frame steps only a little.

```js
const DT = 1 / 120;
let simT = 0;
function mulberry32(a) { return () => { a |= 0; a = (a + 0x6d2b79f5) | 0; let t = Math.imul(a ^ (a >>> 15), 1 | a); t = (t + Math.imul(t ^ (t >>> 7), 61 | t)) ^ t; return ((t ^ (t >>> 14)) >>> 0) / 4294967296; }; }
function resetSim() {
  const realRandom = Math.random;
  Math.random = mulberry32(42);   // seed everything the library draws at build time
  buildSystem();                  // create emitters / fluid buffers
  Math.random = realRandom;
  simT = 0;
}
window.addEventListener("hf-seek", (e) => {
  const t = e.detail.time;
  if (t < simT) resetSim();
  const rng = mulberry32(1000 + Math.floor(simT / DT));
  while (simT + DT <= t) { stepSystem(DT, rng); simT += DT; }
  drawSystem();
});
resetSim();
```

`buildSystem`, `stepSystem` and `drawSystem` wrap the library: for three.quarks, its batched renderer's update with a fixed `dt`; for WebGL Fluid, its update function, after replacing its loop and random splats. If the fork gets hairy, pre-render instead.

## Port interactive

UI effects that fire on clicks (sakuga-vfx and similar): find the function that plays one hit, make it accept a progress value, and drive that from the timeline at the tap time.

```js
const tap = 3.4; // seconds: when the cursor clicks
tl.fromTo(hit, { p: 0 }, { p: 1, duration: 0.35, ease: "none", onUpdate: () => drawHit(hit.p) }, tap);
```

Keep the original license file next to the copied code.

## Manim

Render outside, place as media.

```bash
manim -qh --format=mp4 scenes.py Equation
```

```bash
manim -qh --transparent --format=mov scenes.py Equation
```

Place the file as a clip in HyperFrames; grade and caption it there. Plain `Text` avoids the LaTeX install; `MathTex` needs it.
