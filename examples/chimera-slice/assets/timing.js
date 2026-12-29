// The film's schedule, shared by the 3D scene and the sound script (tools/sfx.py reads timing.json).
// Every number here is in seconds of film time.

// Grid after each knife pass: [columns, rows]. Each pass doubles one axis.
export const GRIDS = [
  [1, 1], [2, 1], [2, 2], [4, 2], [4, 4], [8, 4], [8, 8], [16, 8],
  [16, 16], [32, 16], [32, 32], [64, 32], [64, 64], [128, 64], [128, 128],
];

// Length of each knife pass. Early cuts are slow and heavy, later ones race.
export const PASS = [1.45, 1.3, 1.2, 1.1, 1.0, 0.95, 0.9, 0.88, 0.85, 0.85, 0.85, 0.85, 0.85, 0.85];
// Two more passes refine the flat surface: 128 -> 256 -> crisp vector logo.
export const FINE_PASS = [0.95, 1.05];

export const START = 0.35; // first knife enters
export const FLATTEN = 0.35; // pixels settle flush before the fine passes
export const DURATION = 20;

export function schedule() {
  const passes = [];
  let t = START;
  for (let k = 0; k < PASS.length; k++) {
    const [c0, r0] = GRIDS[k];
    const [c1, r1] = GRIDS[k + 1];
    const axis = c1 > c0 ? "x" : "z";
    passes.push({ k, t0: t, d: PASS[k], axis, from: [c0, r0], to: [c1, r1], kind: "cells" });
    t += PASS[k];
  }
  const flatten = { t0: t, d: FLATTEN };
  t += FLATTEN;
  const fine = [];
  for (let i = 0; i < FINE_PASS.length; i++) {
    fine.push({ k: PASS.length + i, t0: t, d: FINE_PASS[i], axis: i % 2 === 0 ? "x" : "z", kind: "fine" });
    t += FINE_PASS[i];
  }
  const settle = t; // the crisp logo is complete
  return { passes, flatten, fine, settle };
}

// Knife travel across one pass: from -S to +S along the sweep axis, eased.
export const SWEEP = { x: 3.9, z: 4.3 };
export function sweepEase(u) {
  u = Math.min(1, Math.max(0, u));
  return 0.5 - 0.5 * Math.cos(Math.PI * u); // sine in-out
}
// Direction alternates for each knife so it never jumps back across the frame.
export function passDir(k) {
  return Math.floor(k / 2) % 2 === 0 ? 1 : -1;
}
export function knifePos(pass, t) {
  const S = SWEEP[pass.axis];
  const u = (t - pass.t0) / pass.d;
  return passDir(pass.k) * (-S + 2 * S * sweepEase(u));
}
// Time the knife crosses coordinate s during a pass.
export function crossTime(pass, s) {
  const S = SWEEP[pass.axis];
  const dir = passDir(pass.k);
  const e = (s * dir + S) / (2 * S); // eased fraction at crossing
  const u = Math.acos(1 - 2 * e) / Math.PI;
  return pass.t0 + u * pass.d;
}
