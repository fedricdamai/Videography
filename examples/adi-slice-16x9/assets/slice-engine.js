// ADI knife-slice engine: draws the tile, the cuts and the knife for any time t.
// Shared by compositions/slice.html (1:1) and compositions/slice-wide.html (16:9).
window.ADISlice = {
  mount(surf, stage, FW) {
    const S = window.ADI_SCHEDULE;
    const TAU = Math.PI * 2;
    const clamp = (v, a, b) => Math.max(a, Math.min(b, v));
    const lerp = (a, b, u) => a + (b - a) * u;
    const easeIO = (u) => (u < 0.5 ? 4 * u * u * u : 1 - Math.pow(-2 * u + 2, 3) / 2);
    const easeOut = (u) => 1 - Math.pow(1 - u, 3);
    const easeIn = (u) => u * u;
    const seg = (t, a, b) => clamp((t - a) / (b - a), 0, 1);
    function mulberry32(a) {
      return function () {
        a |= 0; a = (a + 0x6d2b79f5) | 0;
        let t = Math.imul(a ^ (a >>> 15), 1 | a);
        t = (t + Math.imul(t ^ (t >>> 7), 61 | t)) ^ t;
        return ((t ^ (t >>> 14)) >>> 0) / 4294967296;
      };
    }

    // ---------- the ADI mark, drawn from its geometry (400-unit icon) ----------
    function roundPoly(ctx, pts, r) {
      const n = pts.length;
      ctx.beginPath();
      for (let i = 0; i < n; i++) {
        const p0 = pts[(i - 1 + n) % n], p1 = pts[i], p2 = pts[(i + 1) % n];
        const rr = Array.isArray(r) ? r[i] : r;
        const sx = (p0[0] + p1[0]) / 2, sy = (p0[1] + p1[1]) / 2;
        if (i === 0) ctx.moveTo(sx, sy);
        ctx.arcTo(p1[0], p1[1], p2[0], p2[1], rr);
      }
      ctx.closePath();
    }
    function bgGradient(ctx) {
      const g = ctx.createLinearGradient(0, 400, 400, 0);
      g.addColorStop(0, "#0626A0");
      g.addColorStop(0.5, "#031864");
      g.addColorStop(0.76, "#020E38");
      g.addColorStop(1, "#00040E");
      return g;
    }
    function markGradient(ctx) {
      const g = ctx.createLinearGradient(0, 100, 0, 232);
      g.addColorStop(0, "#013BFF");
      g.addColorStop(1, "#FD7108");
      return g;
    }
    function drawLogo(ctx, size) {
      ctx.save();
      ctx.scale(size / 400, size / 400);
      ctx.fillStyle = bgGradient(ctx);
      ctx.fillRect(0, 0, 400, 400);
      const mg = markGradient(ctx);
      roundPoly(ctx, [[200, 50], [292, 199], [200, 348], [108, 199]], [10, 7, 10, 7]);
      ctx.fillStyle = mg;
      ctx.fill();
      roundPoly(ctx, [[149, 199], [251, 199], [200, 287]], 6);
      ctx.fillStyle = bgGradient(ctx);
      ctx.fill();
      ctx.beginPath();
      ctx.arc(199.5, 232, 16, 0, TAU);
      ctx.fillStyle = mg;
      ctx.fill();
      ctx.restore();
    }

    // ---------- summed-area table for per-cell average colour ----------
    const R = 512;
    const src = document.createElement("canvas");
    src.width = src.height = R;
    drawLogo(src.getContext("2d"), R);
    const px = src.getContext("2d").getImageData(0, 0, R, R).data;
    const W1 = R + 1;
    const sat = [new Float64Array(W1 * W1), new Float64Array(W1 * W1), new Float64Array(W1 * W1)];
    for (let c = 0; c < 3; c++) {
      const s = sat[c];
      for (let y = 0; y < R; y++) {
        let row = 0;
        for (let x = 0; x < R; x++) {
          row += px[(y * R + x) * 4 + c];
          s[(y + 1) * W1 + x + 1] = s[y * W1 + x + 1] + row;
        }
      }
    }
    function avg(x0, y0, x1, y1) {
      let a = Math.round(x0 * R), b = Math.round(y0 * R), c = Math.round(x1 * R), d = Math.round(y1 * R);
      if (c <= a) c = a + 1;
      if (d <= b) d = b + 1;
      const area = (c - a) * (d - b), out = [0, 0, 0];
      for (let k = 0; k < 3; k++) {
        const s = sat[k];
        out[k] = (s[d * W1 + c] - s[b * W1 + c] - s[d * W1 + a] + s[b * W1 + a]) / area;
      }
      return out;
    }
    const rgb = (c, m = 1, add = 0) =>
      `rgb(${clamp(c[0] * m + add, 0, 255) | 0},${clamp(c[1] * m + add, 0, 255) | 0},${clamp(c[2] * m + add, 0, 255) | 0})`;

    // ---------- layout ----------
    // FW is the frame width the scene was mounted at (1080 square, 1920 wide).
    const FH = 1080;
    const BS = 600;              // board size in px
    const BX = 450 + (FW - FH) / 2, BY = 430; // board origin inside the stage canvas
    const T = 24;                // tile thickness
    stage.width = FW + 420;
    stage.style.width = FW + 420 + "px";
    stage.style.transformOrigin = (FW + 420) / 2 + "px 750px";
    surf.width = FW;
    surf.style.width = FW + "px";
    // knife exit: far enough right that the blade tip clears the frame
    const EXIT_X = (FW + 210 + 0.75 * BS + 120 - BX) / BS;
    const ctx = stage.getContext("2d");
    const layer = document.createElement("canvas");
    layer.width = BS + 8; layer.height = BS + T + 8;
    const lctx = layer.getContext("2d");
    const face = document.createElement("canvas");
    face.width = face.height = BS * 2;
    drawLogo(face.getContext("2d"), BS * 2);

    // ---------- the surface: pale oak, grain running away from camera ----------
    (function drawSurface() {
      const c = surf.getContext("2d");
      const rnd = mulberry32(7);
      const g = c.createLinearGradient(0, 0, FW, FH);
      g.addColorStop(0, "#efe5d3");
      g.addColorStop(1, "#ddcdb3");
      c.fillStyle = g;
      c.fillRect(0, 0, FW, FH);
      for (let i = 0, n = Math.round(260 * FW / FH); i < n; i++) {
        const x0 = rnd() * (FW + 40) - 20, w = 0.6 + rnd() * 2.6, a = 0.025 + rnd() * 0.07;
        const amp = 2 + rnd() * 6, freq = 0.002 + rnd() * 0.006, ph = rnd() * TAU;
        c.strokeStyle = `rgba(${130 + rnd() * 40 | 0},${92 + rnd() * 30 | 0},${55 + rnd() * 20 | 0},${a})`;
        c.lineWidth = w;
        c.beginPath();
        for (let y = -10; y <= 1090; y += 12) {
          const x = x0 + Math.sin(y * freq + ph) * amp;
          y === -10 ? c.moveTo(x, y) : c.lineTo(x, y);
        }
        c.stroke();
      }
      const v = c.createRadialGradient(FW / 2 - 70, 420, 200, FW / 2, 540, 820 * Math.max(1, FW / FH * 0.8));
      v.addColorStop(0, "rgba(255,250,240,0.18)");
      v.addColorStop(1, "rgba(90,60,30,0.16)");
      c.fillStyle = v;
      c.fillRect(0, 0, FW, FH);
    })();

    // ---------- grid state at time t ----------
    const vLines = S.lines.filter((l) => l.axis === "v");
    const hLines = S.lines.filter((l) => l.axis === "h");
    const baseGap = (level) => clamp(0.05 * BS / level, 1.1, 9);
    function finest(lines, t) {
      let m = 1;
      for (const l of lines) if (l.t <= t && l.level > m) m = l.level;
      return m;
    }
    function spring(u) {
      if (u <= 0) return 0;
      return 1 - Math.exp(-11 * u) * Math.cos(17 * u);
    }
    function axisState(lines, t, gapScale) {
      const act = lines.filter((l) => l.t <= t).sort((a, b) => a.pos - b.pos);
      const lvl = finest(lines, t);
      const pos = [0], gap = [0];
      for (const l of act) {
        pos.push(l.pos);
        gap.push(Math.min(baseGap(l.level), baseGap(lvl)) * spring(t - l.t) * gapScale);
      }
      pos.push(1); gap.push(0);
      return { pos, gap };
    }

    function roundRect(c, x, y, w, h, r) {
      if (r < 0.8 || w < 4 || h < 4) { c.rect(x, y, w, h); return; }
      r = Math.min(r, w / 2, h / 2);
      c.moveTo(x + r, y);
      c.arcTo(x + w, y, x + w, y + h, r);
      c.arcTo(x + w, y + h, x, y + h, r);
      c.arcTo(x, y + h, x, y, r);
      c.arcTo(x, y, x + w, y, r);
      c.closePath();
    }

    function gloss(c, x, y, w, h, alpha) {
      if (w < 34 || alpha <= 0) return;
      const lw = clamp(w * 0.012, 1.2, 4);
      c.save();
      c.globalAlpha = alpha;
      c.strokeStyle = "rgba(255,255,255,0.85)";
      c.lineCap = "round";
      c.lineWidth = lw;
      c.beginPath();
      c.moveTo(x + w * 0.055, y + h * 0.1);
      c.lineTo(x + w * 0.055, y + h * 0.24);
      c.moveTo(x + w * 0.66, y + h * 0.935);
      c.lineTo(x + w * 0.86, y + h * 0.935);
      if (w > 200) {
        c.moveTo(x + w * 0.14, y + h * 0.045);
        c.lineTo(x + w * 0.3, y + h * 0.045);
      }
      c.stroke();
      if (w > 200) {
        c.fillStyle = "rgba(255,255,255,0.75)";
        c.beginPath();
        c.ellipse(x + w * 0.3, y + h * 0.47, w * 0.018, w * 0.01, -0.6, 0, TAU);
        c.fill();
        c.beginPath();
        c.ellipse(x + w * 0.12, y + h * 0.74, w * 0.009, w * 0.006, -0.6, 0, TAU);
        c.fill();
      }
      c.restore();
    }

    // ---------- board: cells, sides, sheen ----------
    function drawBoard(t) {
      const gapScale = 1 - easeIO(seg(t, S.resolveStart, S.resolveStart + 0.7));
      const sharp = easeIO(seg(t, S.resolveStart + 0.35, S.resolveEnd));
      const X = axisState(vLines, t, gapScale), Y = axisState(hLines, t, gapScale);
      const nx = X.pos.length - 1, ny = Y.pos.length - 1;
      const glossA = nx * ny <= 64 ? 1 - seg(t, 5.6, 7.0) : 0;
      const c = lctx;
      c.setTransform(1, 0, 0, 1, 4, 4);
      c.clearRect(-4, -4, layer.width, layer.height);
      c.save();
      c.beginPath();
      roundRect(c, 0, 0, BS, BS + T, 30);
      c.clip();

      if (sharp < 1) {
        for (let j = 0; j < ny; j++) {
          const y0 = Y.pos[j] * BS + Y.gap[j] / 2, y1 = Y.pos[j + 1] * BS - Y.gap[j + 1] / 2;
          const h = y1 - y0;
          const cols = [];
          for (let i = 0; i < nx; i++) {
            const x0 = X.pos[i] * BS + X.gap[i] / 2, x1 = X.pos[i + 1] * BS - X.gap[i + 1] / 2;
            cols.push([x0, x1 - x0, avg(X.pos[i], Y.pos[j], X.pos[i + 1], Y.pos[j + 1])]);
          }
          const r = Math.min(0.17 * Math.min(cols[0][1], h), 30);
          // sides first (they only show inside the grooves and along the front edge)
          for (const [x, w, col] of cols) {
            c.beginPath();
            roundRect(c, x, y0 + T * 0.35, w, h + T * 0.65, r);
            c.fillStyle = rgb(col, 0.5);
            c.fill();
          }
          for (const [x, w, col] of cols) {
            c.beginPath();
            roundRect(c, x, y0, w, h, r);
            c.fillStyle = rgb(col, 1.04, 6);
            c.fill();
            if (w >= 7 && h >= 7) {
              const bv = clamp(h * 0.06, 1, 5);
              c.fillStyle = "rgba(255,255,255,0.16)";
              c.fillRect(x + r * 0.6, y0 + 0.5, w - r * 1.2, bv);
              c.fillStyle = "rgba(0,0,30,0.18)";
              c.fillRect(x + r * 0.6, y0 + h - bv - 0.5, w - r * 1.2, bv);
            }
            gloss(c, x, y0, w, h, glossA);
          }
        }
      }
      if (sharp > 0) {
        c.save();
        c.globalAlpha = sharp;
        c.beginPath();
        roundRect(c, 0, T * 0.35, BS, BS + T * 0.65, 30);
        const sg = c.createLinearGradient(0, BS, 0, BS + T);
        sg.addColorStop(0, "#020c33");
        sg.addColorStop(1, "#010618");
        c.fillStyle = sg;
        c.fill();
        c.beginPath();
        roundRect(c, 0, 0, BS, BS, 30);
        c.clip();
        c.drawImage(face, 0, 0, BS, BS);
        c.restore();
      }
      c.restore();
      // soft key light from the upper left, on the tile only
      c.save();
      c.globalCompositeOperation = "source-atop";
      const sh = c.createLinearGradient(0, 0, BS, BS);
      sh.addColorStop(0, "rgba(255,255,255,0.10)");
      sh.addColorStop(0.5, "rgba(255,255,255,0)");
      sh.addColorStop(1, "rgba(0,0,20,0.10)");
      c.fillStyle = sh;
      c.fillRect(0, 0, BS, BS + T);
      // the glint: one pass of light across the finished face
      const gu = seg(t, S.glint, S.glint + 0.9);
      if (gu > 0 && gu < 1) {
        const gx = lerp(-0.5, 1.5, easeIO(gu)) * BS;
        const gg = c.createLinearGradient(gx - 160, gx - 160, gx + 160, gx + 160);
        gg.addColorStop(0, "rgba(255,255,255,0)");
        gg.addColorStop(0.5, "rgba(255,255,255,0.30)");
        gg.addColorStop(1, "rgba(255,255,255,0)");
        c.globalCompositeOperation = "lighter";
        c.fillStyle = gg;
        c.fillRect(0, 0, BS, BS);
      }
      c.restore();
      // final gloss marks return after the glint
      const endGloss = easeOut(seg(t, S.glint + 0.4, S.glint + 1.2));
      if (endGloss > 0) gloss(c, 0, 0, BS, BS, endGloss * 0.9);
    }

    // ---------- the knife ----------
    const keys = [];
    keys.push({ t: 0, a: 0, x: 0.5, y: 2.1, lift: 1 });
    keys.push({ t: 0.3, a: 0, x: 0.5, y: 2.1, lift: 1 });
    keys.push({ t: 0.95, a: 0, x: 0.5, y: 0.5, lift: 1 });
    for (const h of S.hits) {
      const p = h.axis === "v" ? { a: 0, x: h.pos, y: 0.5 } : { a: -Math.PI / 2, x: 0.5, y: h.pos };
      const dwell = h.strength >= 1 ? 0.2 : 0.045;
      keys.push({ t: h.t, ...p, lift: 0 });
      keys.push({ t: h.t + dwell, ...p, lift: 0 });
    }
    const lastK = keys[keys.length - 1];
    keys.push({ t: lastK.t + 0.55, a: lastK.a, x: EXIT_X, y: lastK.y, lift: 1 });

    function knifeAt(t) {
      if (t <= keys[0].t) return keys[0];
      for (let i = 0; i < keys.length - 1; i++) {
        const k0 = keys[i], k1 = keys[i + 1];
        if (t >= k0.t && t < k1.t) {
          const u = (t - k0.t) / (k1.t - k0.t);
          const e = easeIO(u);
          let lift;
          if (k0.lift === 0 && k1.lift === 0) {
            const span = k1.t - k0.t;
            const peak = clamp((span - 0.08) / 0.9, 0.22, 1);
            lift = peak * Math.pow(Math.sin(Math.PI * u), 0.8);
          } else if (k1.lift === 0) {
            lift = lerp(k0.lift, 0, easeIn(u));
          } else {
            lift = lerp(k0.lift, k1.lift, easeOut(u));
          }
          // swing the angle the short way
          return { a: lerp(k0.a, k1.a, e), x: lerp(k0.x, k1.x, e), y: lerp(k0.y, k1.y, e), lift };
        }
      }
      return keys[keys.length - 1];
    }

    function knifePath(c, part) {
      // local units in px, blade along -y, tip up; origin at the board-plane anchor
      const L0 = -0.7 * BS, L1 = 0.53 * BS, bw = 30;
      c.beginPath();
      if (part === "blade") {
        c.moveTo(-bw / 2, L1);
        c.lineTo(-bw / 2, L0 + 40);
        c.quadraticCurveTo(-bw / 2, L0, bw / 2, L0 - 6);
        c.lineTo(bw / 2, L1);
        c.closePath();
      } else if (part === "bolster") {
        c.rect(-bw / 2 - 3, L1, bw + 6, 18);
      } else if (part === "handle") {
        roundRect(c, -bw / 2 - 4, L1 + 18, bw + 8, 0.42 * BS, 12);
      } else {
        c.moveTo(-bw / 2, L1);
        c.lineTo(-bw / 2, L0 + 40);
        c.quadraticCurveTo(-bw / 2, L0, bw / 2, L0 - 6);
        c.lineTo(bw / 2, L1);
        c.lineTo(bw / 2 + 3, L1);
        c.lineTo(bw / 2 + 4, L1 + 18 + 0.42 * BS);
        c.lineTo(-bw / 2 - 4, L1 + 18 + 0.42 * BS);
        c.lineTo(-bw / 2 - 3, L1);
        c.closePath();
      }
    }

    function drawKnife(t) {
      const k = knifeAt(t);
      if (k.x >= EXIT_X - 0.01 || k.y > 2.05) return;
      const ax = BX + k.x * BS, ay = BY + k.y * BS;
      // shadow on the board plane
      ctx.save();
      ctx.translate(ax + 5 + k.lift * 34, ay + 9 + k.lift * 46);
      ctx.rotate(k.a);
      ctx.filter = `blur(${(2.5 + k.lift * 12).toFixed(2)}px)`;
      knifePath(ctx, "all");
      ctx.fillStyle = `rgba(20,18,40,${(0.42 - k.lift * 0.16).toFixed(3)})`;
      ctx.fill();
      ctx.restore();
      // the knife itself, raised toward camera when lifted
      ctx.save();
      ctx.translate(ax - k.lift * 6, ay - k.lift * 16);
      ctx.rotate(k.a);
      const s = 1 + k.lift * 0.045;
      ctx.scale(s, s);
      const bw = 30;
      const g = ctx.createLinearGradient(-bw / 2, 0, bw / 2, 0);
      g.addColorStop(0, "#c9ced6");
      g.addColorStop(0.36, "#dfe3e8");
      g.addColorStop(0.4, "#9aa2ad");
      g.addColorStop(0.46, "#eef1f4");
      g.addColorStop(0.9, "#fbfcfd");
      g.addColorStop(1, "#ffffff");
      knifePath(ctx, "blade");
      ctx.fillStyle = g;
      ctx.fill();
      ctx.strokeStyle = "rgba(90,98,110,0.55)";
      ctx.lineWidth = 1;
      ctx.stroke();
      knifePath(ctx, "bolster");
      const bg = ctx.createLinearGradient(-bw / 2, 0, bw / 2, 0);
      bg.addColorStop(0, "#8d949e");
      bg.addColorStop(0.5, "#e6e9ed");
      bg.addColorStop(1, "#9aa1ab");
      ctx.fillStyle = bg;
      ctx.fill();
      knifePath(ctx, "handle");
      const hg = ctx.createLinearGradient(-bw / 2, 0, bw / 2, 0);
      hg.addColorStop(0, "#050a24");
      hg.addColorStop(0.45, "#16224f");
      hg.addColorStop(1, "#060b26");
      ctx.fillStyle = hg;
      ctx.fill();
      const L1 = 0.53 * BS + 18;
      ctx.fillStyle = "#FD7108";
      ctx.fillRect(-bw / 2 - 4, L1 + 22, bw + 8, 7);
      ctx.fillRect(-bw / 2 - 4, L1 + 36, bw + 8, 7);
      ctx.fillRect(-bw / 2 - 4, L1 + 0.42 * BS - 44, bw + 8, 7);
      ctx.restore();
    }

    // ---------- frame ----------
    function renderAt(t) {
      // camera: a slow settle from a steeper angle to a flatter, closer one
      const cu = easeIO(seg(t, 0, S.duration - 3));
      const settle = t > S.resolveEnd - 0.2
        ? 1 + 0.012 * Math.exp(-5 * (t - S.resolveEnd + 0.2)) * Math.sin(12 * (t - S.resolveEnd + 0.2))
        : 1;
      const rx = lerp(24, 13, cu), sc = lerp(1.0, 1.07, cu) * settle;
      stage.style.transform = `perspective(2000px) rotateX(${rx.toFixed(3)}deg) scale(${sc.toFixed(4)})`;

      ctx.setTransform(1, 0, 0, 1, 0, 0);
      ctx.clearRect(0, 0, stage.width, stage.height);
      // coloured contact glow under the tile
      ctx.save();
      ctx.shadowColor = "rgba(14,44,190,0.42)";
      ctx.shadowBlur = 60;
      ctx.shadowOffsetX = 10000;
      ctx.shadowOffsetY = 26;
      ctx.beginPath();
      roundRect(ctx, BX - 10000 + 8, BY + 14, BS - 16, BS, 30);
      ctx.fillStyle = "#000";
      ctx.fill();
      ctx.restore();

      drawBoard(t);
      ctx.drawImage(layer, BX - 4, BY - 4);
      drawKnife(t);
    }

    return renderAt;
  },
};
