// The film's schedule: one knife and every cut it makes, shared by the 3D scene (render.js)
// and the sound (sound/cues.mjs). Every number is in seconds of film time or world units.
//
// The knife moves like a hand: it swings in, stops on a cut line, presses down through the
// jelly, holds, lifts, glides to the next line. Between directions it pivots in a diagonal arc.
// Once there are too many lines to stop on (8 and up), it presses once and drags through.

export const HALF = 2; // half the tile width
export const THICK = 0.36; // tile height
export const Y_HOVER = THICK + 0.12; // blade edge clear of the jelly
export const Y_CUT = 0.02; // blade edge at the board

// Grid after each pass: [columns, rows]. Each pass doubles one axis.
export const GRIDS = [
  [1, 1], [2, 1], [2, 2], [4, 2], [4, 4], [8, 4], [8, 8], [16, 8],
  [16, 16], [32, 16], [32, 32], [64, 32], [64, 64], [128, 64], [128, 128],
];

export const START = 0.15; // knife starts swinging in
// Time spent on each line when the knife stops per line, by line count.
const STEP = { 1: 1.0, 2: 0.55, 4: 0.3 };
// Drag time across the tile for the dense passes (pass index -> seconds), then the 2 flat passes.
const DRAG = [0, 0, 0, 0, 0, 0, 0.62, 0.6, 0.56, 0.54, 0.5, 0.48, 0.46, 0.46];
const FINE_DRAG = [0.6, 0.66];
const SWING = 0.42; // pivot between directions
const ENTER = 0.85; // first swing in from off-frame
export const HOLD_END = 3.2; // the crisp logo holds after the last cut
export const DURATION = 24;

// Knife pose: px/pz = where the blade's middle sits on the table, yaw = 0 for a blade along x
// (handle right), -PI/2 for a blade along z (handle toward camera), lean = blade tilt, y = edge.
function lineDir(axis, s) {
  return axis === "x"
    ? { px: s, pz: 0.25, yaw: -Math.PI / 2, lean: -0.34 }
    : { px: -0.25, pz: s, yaw: 0, lean: 0.1 };
}

// Direction alternates for each axis so the knife never doubles back across the frame.
export function passDir(k) {
  return Math.floor(k / 2) % 2 === 0 ? 1 : -1;
}

const EASES = {
  lin: (u) => u,
  sine: (u) => 0.5 - 0.5 * Math.cos(Math.PI * u),
  in: (u) => u * u * (3 - 2 * u) * 0.35 + u * u * 0.65, // slow start, firm landing
  out: (u) => 1 - (1 - u) * (1 - u),
  drag: (u) => 0.72 * u + 0.28 * (0.5 - 0.5 * Math.cos(Math.PI * u)),
};

function solve(ease, target) {
  let lo = 0, hi = 1;
  for (let i = 0; i < 40; i++) {
    const mid = (lo + hi) / 2;
    if (EASES[ease](mid) < target) lo = mid;
    else hi = mid;
  }
  return (lo + hi) / 2;
}

function build() {
  const segs = [];
  let t = START;
  let pose = { px: 4.9, pz: 1.4, yaw: -Math.PI / 2 + 0.7, lean: -0.25, y: Y_HOVER + 0.6 };
  const go = (to, d, ease, arc = 0) => {
    const b = { ...pose, ...to };
    segs.push({ t0: t, t1: t + d, a: pose, b, ease, arc });
    pose = b;
    t += d;
  };
  const hold = (d) => go({}, d, "lin");

  const passes = [];
  const defs = [];
  for (let k = 0; k < GRIDS.length - 1; k++) {
    const [c0, r0] = GRIDS[k];
    const [c1] = GRIDS[k + 1];
    const axis = c1 > c0 ? "x" : "z";
    defs.push({ k, kind: "cells", axis, from: GRIDS[k], to: GRIDS[k + 1], n: axis === "x" ? c0 : r0 });
  }
  const nCells = defs.length;
  FINE_DRAG.forEach((_, i) => defs.push({ k: nCells + i, kind: "fine", axis: i % 2 === 0 ? "x" : "z", n: 24 }));

  let flatten = null;
  for (const def of defs) {
    const p = { ...def, t0: t, cut: new Array(def.n).fill(Infinity) };
    const dir = passDir(def.k);
    const pitch = (2 * HALF) / def.n;
    const lines = Array.from({ length: def.n }, (_, a) => ({ a, s: -HALF + (a + 0.5) * pitch }));
    if (dir < 0) lines.reverse();
    const swing = def.k === 0 ? ENTER : SWING;
    const turning = def.k > 0; // the knife pivots between directions
    if (def.kind === "fine" && def.k === nCells) flatten = { t0: t, d: swing };

    if (def.kind === "cells" && def.n <= 4) {
      const step = STEP[def.n];
      go({ ...lineDir(def.axis, lines[0].s), y: Y_HOVER }, swing, "sine", turning ? 0.3 : 0);
      lines.forEach((ln, i) => {
        if (i > 0) go(lineDir(def.axis, ln.s), 0.24 * step, "sine");
        go({ y: Y_CUT }, 0.4 * step, "in");
        p.cut[ln.a] = t; // blade bottoms out: the halves let go
        hold(0.14 * step);
        go({ y: Y_HOVER }, 0.22 * step, "out");
      });
    } else {
      const s0 = dir * -(HALF + 0.1), s1 = dir * (HALF + 0.1);
      go({ ...lineDir(def.axis, s0), y: Y_HOVER }, swing, "sine", 0.3);
      go({ y: Y_CUT }, 0.12, "in");
      const D = def.kind === "fine" ? FINE_DRAG[def.k - nCells] : DRAG[def.k];
      const d0 = t;
      go(lineDir(def.axis, s1), D, "drag");
      p.drag = { t0: d0, t1: t, s0, s1 };
      for (const ln of lines) p.cut[ln.a] = d0 + solve("drag", (ln.s - s0) / (s1 - s0)) * D;
      go({ y: Y_HOVER }, 0.1, "out");
    }
    p.t1 = t;
    passes.push(p);
  }
  const settle = t;
  // lift away and swing out of frame
  hold(0.25);
  go({ px: 6.2, pz: -1.6, yaw: 0.55, lean: 0.1, y: Y_HOVER + 0.7 }, 0.95, "sine");
  return {
    segs,
    passes: passes.filter((p) => p.kind === "cells"),
    fine: passes.filter((p) => p.kind === "fine"),
    flatten,
    settle,
  };
}

let cached = null;
export function schedule() {
  if (!cached) cached = build();
  return cached;
}

// Where the knife is at time t.
export function knifePose(t) {
  const { segs } = schedule();
  if (t <= segs[0].t0) return { ...segs[0].a, visible: true };
  for (const s of segs) {
    if (t < s.t1) {
      const u = (t - s.t0) / (s.t1 - s.t0);
      const e = EASES[s.ease](u);
      const out = {};
      for (const key of Object.keys(s.a)) out[key] = s.a[key] + (s.b[key] - s.a[key]) * e;
      out.y += s.arc * Math.sin(Math.PI * u);
      return out;
    }
  }
  return { ...segs[segs.length - 1].b };
}

// The knife's coordinate along a pass's axis (where the blade crosses the tile).
export function bladeAlong(pose, axis) {
  return axis === "x" ? pose.px : pose.pz;
}

// 0 when hovering, 1 when the edge is at the board.
export function pressDepth(pose) {
  return Math.min(1, Math.max(0, (THICK - pose.y) / (THICK - Y_CUT)));
}
