// Writes sound/cues.json: when each knife pass starts and when the blade crosses each cut line.
// Reads the same schedule the picture uses, so the sound cannot drift from the cuts.
import { writeFileSync } from "node:fs";
import { GRIDS, schedule, crossTime } from "../assets/timing.js";

const HALF = 2; // half the tile width, as in render.js
const S = schedule();
const passes = S.passes.map((p) => {
  const n = p.axis === "x" ? p.from[0] : p.from[1];
  const pitch = (2 * HALF) / n;
  const cuts = [];
  for (let a = 0; a < n; a++) cuts.push(crossTime(p, -HALF + (a + 0.5) * pitch));
  return { k: p.k, t0: p.t0, d: p.d, axis: p.axis, cuts: cuts.sort((a, b) => a - b) };
});
const fine = S.fine.map((p) => {
  const cuts = [];
  const n = 24; // the flat passes refine continuously: a fast run of small cuts
  for (let a = 0; a < n; a++) cuts.push(crossTime(p, -HALF + (a + 0.5) * ((2 * HALF) / n)));
  return { k: p.k, t0: p.t0, d: p.d, axis: p.axis, cuts: cuts.sort((a, b) => a - b), fine: true };
});
writeFileSync(new URL("./cues.json", import.meta.url), JSON.stringify({ passes: [...passes, ...fine], settle: S.settle, grids: GRIDS.length }, null, 1));
console.log("passes", passes.length + fine.length, "settle", S.settle.toFixed(2));
