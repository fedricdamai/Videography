// One source of truth for the cut timing. The scene draws from it and
// build.py mixes one chop per hit from it. Times in seconds.
(function () {
  const S = { lines: [], hits: [], groups: [] };

  // Opening cuts: one line per stroke, slow, each its own moment.
  const singles = [
    { axis: "v", at: 1.2, pos: [0.5], level: 2 },
    { axis: "h", at: 2.5, pos: [0.5], level: 2 },
    { axis: "v", at: 3.6, pos: [0.25], level: 4 },
    { axis: "v", at: 4.1, pos: [0.75], level: 4 },
    { axis: "h", at: 4.8, pos: [0.25], level: 4 },
    { axis: "h", at: 5.3, pos: [0.75], level: 4 },
  ];
  for (const s of singles) {
    S.hits.push({ t: s.at, axis: s.axis, pos: s.pos[0], strength: 1 });
    S.lines.push({ axis: s.axis, pos: s.pos[0], t: s.at, level: s.level });
  }

  // Bursts: each one doubles a single axis, the knife marching across.
  const order = [
    ["v", 8], ["h", 8], ["v", 16], ["h", 16],
    ["v", 32], ["h", 32], ["v", 64], ["h", 64],
  ];
  const groupDur = 1.35, groupGap = 0.32;
  let t0 = 6.1;
  for (const [axis, n] of order) {
    const newLines = [];
    for (let i = 0; i < n / 2; i++) newLines.push((2 * i + 1) / n);
    const hits = Math.min(newLines.length, 10);
    const step = groupDur / hits;
    const per = newLines.length / hits;
    const g = { axis, n, start: t0, end: t0 + groupDur, hits: [] };
    for (let j = 0; j < hits; j++) {
      const t = t0 + (j + 0.5) * step;
      const chunk = newLines.slice(Math.round(j * per), Math.round((j + 1) * per));
      for (const p of chunk) S.lines.push({ axis, pos: p, t, level: n });
      const pos = chunk[chunk.length - 1];
      const hit = { t, axis, pos, strength: 0.72 };
      S.hits.push(hit);
      g.hits.push(hit);
    }
    S.groups.push(g);
    t0 += groupDur + groupGap;
  }

  S.lastHit = S.hits[S.hits.length - 1].t;
  S.resolveStart = S.lastHit + 0.55; // grooves close, pixels melt into the mark
  S.resolveEnd = S.resolveStart + 1.3;
  S.glint = S.resolveEnd + 0.35;
  S.duration = 26;

  if (typeof window !== "undefined") window.ADI_SCHEDULE = S;
  if (typeof module !== "undefined") module.exports = S;
})();
