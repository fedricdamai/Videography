// Writes sound/cues.json: when the knife swings in and when its blade cuts each line.
// Reads the same schedule the picture uses, so the sound cannot drift from the cuts.
import { writeFileSync } from "node:fs";
import { schedule, DURATION } from "../assets/timing.js";

const S = schedule();
const all = [...S.passes, ...S.fine].map((p) => ({
  k: p.k,
  t0: p.t0,
  axis: p.axis,
  n: p.n,
  drag: Boolean(p.drag),
  fine: p.kind === "fine",
  cuts: [...p.cut].sort((a, b) => a - b),
}));
writeFileSync(
  new URL("./cues.json", import.meta.url),
  JSON.stringify({ passes: all, settle: S.settle, duration: DURATION }, null, 1),
);
console.log("passes", all.length, "settle", S.settle.toFixed(2), "duration", DURATION);
