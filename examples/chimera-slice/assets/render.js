// Chimera Wallet: the knife slice reveal.
// A navy jelly tile on a wood table. A knife halves the grid on every pass (1 cell -> 16,384),
// each new cell takes the colour of the logo under it, then the pixels melt into the crisp mark.
//
// HyperFrames contract: setup is one window.__hf.buildReady promise; every frame is drawn from
// the hf-seek time alone, so frames can render in any order.
import * as THREE from "./vendor/three.module.min.js";
import { RoundedBoxGeometry } from "./vendor/RoundedBoxGeometry.js";
import { GRIDS, schedule, knifePos, crossTime, passDir, SWEEP, DURATION } from "./timing.js";

const READY_KEY = "chimera-slice";
const root = document.querySelector("[data-composition-id]");
const canvas = document.getElementById("slice-canvas");
const WIDTH = Number(root.dataset.width);
const HEIGHT = Number(root.dataset.height);
const css = getComputedStyle(document.documentElement);
const cssColor = (name, fallback) => (css.getPropertyValue(name).trim() || fallback);

// ---------- brand ----------
const BRAND = {
  tile: cssColor("--color-tile", "#151326"), // Chimera navy
  ink: cssColor("--color-ink", "#ffffff"), // mark + CHIMERA
  accent: cssColor("--color-accent", "#1dff78"), // WALLET green
  glow: cssColor("--color-glow", "#00fc6a"),
};

// ---------- geometry of the set ----------
const TILE = 4; // tile width in world units
const HALF = TILE / 2;
const THICK = 0.36; // tile height
const MAX_R = 0.17; // corner radius of the whole tile

const S = schedule();
const LAST = S.passes.length - 1;

// ---------- deterministic noise ----------
function hash(i, j = 0) {
  let h = (i * 374761393 + j * 668265263) ^ 0x5bd1e995;
  h = Math.imul(h ^ (h >>> 13), 1274126177);
  return ((h ^ (h >>> 16)) >>> 0) / 4294967296;
}
function vnoise(x, y) {
  const xi = Math.floor(x), yi = Math.floor(y);
  const xf = x - xi, yf = y - yi;
  const u = xf * xf * (3 - 2 * xf), v = yf * yf * (3 - 2 * yf);
  const a = hash(xi, yi), b = hash(xi + 1, yi), c = hash(xi, yi + 1), d = hash(xi + 1, yi + 1);
  return a + (b - a) * u + (c - a) * v + (a - b - c + d) * u * v;
}

// ---------- textures ----------
function woodTexture(size = 2048) {
  const c = document.createElement("canvas");
  c.width = c.height = size;
  const ctx = c.getContext("2d");
  const img = ctx.createImageData(size, size);
  const light = [236, 216, 186], dark = [204, 172, 132];
  for (let y = 0; y < size; y++) {
    for (let x = 0; x < size; x++) {
      const warp = vnoise(x * 0.003, y * 0.0022) * 170 + vnoise(x * 0.012, y * 0.006) * 30;
      const g = (x + warp) / 31 + vnoise(x * 0.006, y * 0.0015) * 2.2;
      const ring = Math.pow(Math.abs(Math.sin(g * Math.PI)), 22) * (0.4 + 0.6 * vnoise(x * 0.01, y * 0.004)); // grain lines
      const band = vnoise(x * 0.012, y * 0.0007); // broad tone bands
      const fleck = vnoise(x * 0.5, y * 0.04) * 0.08;
      let m = 0.12 + band * 0.55 + ring * 0.42 + fleck;
      m = Math.min(1, Math.max(0, m));
      const i = (y * size + x) * 4;
      img.data[i] = light[0] + (dark[0] - light[0]) * m;
      img.data[i + 1] = light[1] + (dark[1] - light[1]) * m;
      img.data[i + 2] = light[2] + (dark[2] - light[2]) * m;
      img.data[i + 3] = 255;
    }
  }
  ctx.putImageData(img, 0, 0);
  const tex = new THREE.CanvasTexture(c);
  tex.colorSpace = THREE.SRGBColorSpace;
  tex.anisotropy = 8;
  return tex;
}

function glowRing(color, size, inset, blur, hole) {
  const c = document.createElement("canvas");
  c.width = c.height = size;
  const ctx = c.getContext("2d");
  ctx.filter = `blur(${blur}px)`;
  ctx.fillStyle = color;
  ctx.beginPath();
  ctx.roundRect(inset, inset, size - 2 * inset, size - 2 * inset, size * 0.06);
  ctx.fill();
  ctx.globalCompositeOperation = "destination-out";
  ctx.filter = `blur(${blur * 0.6}px)`;
  ctx.beginPath();
  ctx.roundRect(hole, hole, size - 2 * hole, size - 2 * hole, size * 0.04);
  ctx.fill();
  const tex = new THREE.CanvasTexture(c);
  tex.colorSpace = THREE.SRGBColorSpace;
  return tex;
}

function blurRect(color, size, inset, blur, alpha) {
  const c = document.createElement("canvas");
  c.width = c.height = size;
  const ctx = c.getContext("2d");
  ctx.filter = `blur(${blur}px)`;
  ctx.globalAlpha = alpha;
  ctx.fillStyle = color;
  ctx.beginPath();
  ctx.roundRect(inset, inset, size - 2 * inset, size - 2 * inset, size * 0.06);
  ctx.fill();
  const tex = new THREE.CanvasTexture(c);
  tex.colorSpace = THREE.SRGBColorSpace;
  return tex;
}

async function loadImage(src) {
  const img = new Image();
  img.src = src;
  await img.decode();
  return img;
}

// The lockup as supplied (223 x 142 px artboard): mark, CHIMERA, WALLET.
// Drawn onto a square canvas that maps 1:1 to the tile's top face.
async function logoCanvas(size) {
  const [mark, word] = await Promise.all([
    loadImage("assets/logo/chimera-mark.svg"),
    loadImage("assets/logo/chimera-wordmark.svg"),
  ]);
  await document.fonts.load('600 40px "Titillium Web"');
  const c = document.createElement("canvas");
  c.width = c.height = size;
  const ctx = c.getContext("2d");
  const s = (0.72 * size) / 223; // lockup is 72% of the tile width
  const ox = (size - 223 * s) / 2;
  const oy = (size - 142 * s) / 2 - 1 * s;
  ctx.drawImage(mark, ox + 94 * s, oy + 1 * s, 35 * s, 85 * s);
  ctx.drawImage(word, ox, oy + 98 * s, 223 * s, 36 * s);
  // WALLET: Titillium Web (the site's face), tracked out to the lockup's 93 px span.
  const capPx = 7.2 * s;
  ctx.font = `600 ${capPx / 0.69}px "Titillium Web"`;
  ctx.fillStyle = BRAND.accent;
  ctx.textBaseline = "alphabetic";
  ctx.letterSpacing = "0px";
  const w0 = ctx.measureText("WALLET").width;
  const spacing = (93 * s - w0) / 5;
  ctx.letterSpacing = `${spacing}px`;
  ctx.textAlign = "left";
  ctx.fillText("WALLET", ox + 65 * s, oy + 143 * s);
  return c;
}

// How much of the logo colour a cell takes from its coverage. Coarse cells barely tint;
// a cell mostly covered by a stroke reads as the stroke.
function lift(cov) {
  return Math.pow(Math.min(1, cov * 1.35), 1.3);
}

// Per-cell colour fields for every grid, from the logo raster.
function cellFields(logo) {
  const N = 1024;
  const c = document.createElement("canvas");
  c.width = c.height = N;
  const ctx = c.getContext("2d");
  ctx.drawImage(logo, 0, 0, N, N);
  const px = ctx.getImageData(0, 0, N, N).data;
  const tileS = new THREE.Color(BRAND.tile).convertLinearToSRGB();
  const fields = GRIDS.map(([cols, rows]) => {
    const out = new Float32Array(cols * rows * 3);
    const bw = N / cols, bh = N / rows;
    for (let r = 0; r < rows; r++) {
      for (let q = 0; q < cols; q++) {
        let R = 0, G = 0, B = 0, A = 0, n = 0;
        const x0 = Math.floor(q * bw), x1 = Math.floor((q + 1) * bw);
        const y0 = Math.floor(r * bh), y1 = Math.floor((r + 1) * bh);
        const step = Math.max(1, Math.floor((x1 - x0) / 24));
        for (let y = y0; y < y1; y += step) {
          for (let x = x0; x < x1; x += step) {
            const i = (y * N + x) * 4;
            const a = px[i + 3] / 255;
            R += (px[i] / 255) * a; G += (px[i + 1] / 255) * a; B += (px[i + 2] / 255) * a;
            A += a; n++;
          }
        }
        const cov = A / n;
        const k = lift(cov);
        // mix in sRGB (perceptual), then hand three linear values
        const ink = A > 0 ? new THREE.Color().setRGB(R / A, G / A, B / A, THREE.SRGBColorSpace) : new THREE.Color(1, 1, 1);
        const a = tileS.clone(), b = ink.clone().convertLinearToSRGB();
        const jitter = 1 + (hash(q + cols * 31, r + rows * 17) - 0.5) * 0.1;
        a.multiplyScalar(jitter).lerp(b, k);
        const col = a.convertSRGBToLinear();
        const j = (r * cols + q) * 3;
        out[j] = col.r; out[j + 1] = col.g; out[j + 2] = col.b;
      }
    }
    return out;
  });
  return fields;
}

// Pixelated logo (for the fine passes on the flat surface).
function pixelated(logo, n, size) {
  const small = document.createElement("canvas");
  small.width = small.height = n;
  const sctx = small.getContext("2d");
  sctx.imageSmoothingQuality = "high";
  sctx.drawImage(logo, 0, 0, n, n);
  // Same coverage lift as the cells so the swap does not flash.
  const d = sctx.getImageData(0, 0, n, n);
  for (let i = 0; i < d.data.length; i += 4) {
    const cov = d.data[i + 3] / 255;
    d.data[i + 3] = 255 * lift(cov);
  }
  sctx.putImageData(d, 0, 0);
  const c = document.createElement("canvas");
  c.width = c.height = size;
  const ctx = c.getContext("2d");
  ctx.imageSmoothingEnabled = false;
  ctx.drawImage(small, 0, 0, size, size);
  return c;
}

// ---------- the rounded-cell shader patch ----------
// Every instance is a rounded box whose corner radius is in world units, so a 2:1 cell keeps
// round corners. iSize = half extents, iRadius = corner radius.
const R0 = 0.25;
function patchRounded(material) {
  material.onBeforeCompile = (shader) => {
    shader.vertexShader = shader.vertexShader
      .replace(
        "#include <common>",
        `#include <common>
        attribute vec3 iSize;
        attribute float iRadius;
        vec3 roundedCell(vec3 p, vec3 n) {
          vec3 s = sign(p);
          return s * (iSize - vec3(iRadius)) + n * iRadius;
        }`,
      )
      .replace("#include <begin_vertex>", "vec3 transformed = roundedCell(position, normal);");
  };
  return material;
}

// ---------- studio environment (reflections only) ----------
function studioEnvironment() {
  const env = new THREE.Scene();
  const room = new THREE.Mesh(
    new THREE.SphereGeometry(30, 32, 16),
    new THREE.MeshBasicMaterial({ color: "#2a2622", side: THREE.BackSide }),
  );
  env.add(room);
  // warm floor bounce from the table
  const floor = new THREE.Mesh(new THREE.PlaneGeometry(60, 60), new THREE.MeshBasicMaterial({ color: "#8a7a62" }));
  floor.rotation.x = -Math.PI / 2;
  floor.position.y = -2;
  env.add(floor);
  const light = (w, h, x, y, z, v) => {
    const m = new THREE.Mesh(new THREE.PlaneGeometry(w, h), new THREE.MeshBasicMaterial({ color: new THREE.Color(v, v, v * 0.97), side: THREE.DoubleSide }));
    m.position.set(x, y, z);
    m.lookAt(0, 0, 0);
    env.add(m);
  };
  light(9, 3.5, -2, 14, -10, 4.5); // softbox, up and behind the tile
  light(1.2, 18, -12, 10, -4, 14); // left strip
  light(1.2, 18, 12, 9, -6, 10); // right strip
  light(10, 3, 0, 6, 14, 2.2); // faint fill from the camera side
  return env;
}

// ---------- scene ----------
const renderer = new THREE.WebGLRenderer({ canvas, antialias: true, preserveDrawingBuffer: true });
renderer.setPixelRatio(1);
renderer.setSize(WIDTH, HEIGHT, false);
renderer.toneMapping = THREE.NeutralToneMapping;
renderer.toneMappingExposure = 1.0;
renderer.outputColorSpace = THREE.SRGBColorSpace;
renderer.shadowMap.enabled = true;
renderer.shadowMap.type = THREE.PCFSoftShadowMap;

const scene = new THREE.Scene();
const pmrem = new THREE.PMREMGenerator(renderer);
scene.environment = pmrem.fromScene(studioEnvironment(), 0.02).texture;
scene.environmentIntensity = 1.0;
scene.background = new THREE.Color("#e9dcc4");

const camera = new THREE.PerspectiveCamera(30, WIDTH / HEIGHT, 0.1, 100);

const hemi = new THREE.HemisphereLight("#fff6ea", "#b59f7f", 0.9);
scene.add(hemi);
const key = new THREE.DirectionalLight("#fff4e4", 2.4);
key.position.set(-5.5, 8.5, 2.6);
key.castShadow = true;
key.shadow.mapSize.set(2048, 2048);
key.shadow.camera.left = -5.5; key.shadow.camera.right = 5.5;
key.shadow.camera.top = 5.5; key.shadow.camera.bottom = -5.5;
key.shadow.camera.near = 2; key.shadow.camera.far = 20;
key.shadow.bias = -0.0004;
key.shadow.normalBias = 0.01;
key.shadow.radius = 5;
scene.add(key);

// table
let table, glow, contact;
// cells: three detail levels so 16k cells stay cheap
const cellMeshes = [];
const MAXN = 128 * 128;
let fields;
// flat decal for the fine passes
let decal, decalCanvas, decalCtx, decalTex, pix128, pix256, crisp;
// knives
let knifeV, knifeH;

const cellMaterial = patchRounded(
  new THREE.MeshPhysicalMaterial({
    color: "#ffffff",
    roughness: 0.34,
    metalness: 0,
    clearcoat: 1,
    clearcoatRoughness: 0.07,
    envMapIntensity: 1.15,
  }),
);
const cellDepth = patchRounded(new THREE.MeshDepthMaterial({ depthPacking: THREE.RGBADepthPacking }));

function makeCellMesh(segments) {
  const geo = new RoundedBoxGeometry(1, 1, 1, segments, R0);
  geo.setAttribute("iSize", new THREE.InstancedBufferAttribute(new Float32Array(MAXN * 3), 3));
  geo.setAttribute("iRadius", new THREE.InstancedBufferAttribute(new Float32Array(MAXN), 1));
  const mesh = new THREE.InstancedMesh(geo, cellMaterial, MAXN);
  mesh.instanceColor = new THREE.InstancedBufferAttribute(new Float32Array(MAXN * 3), 3);
  mesh.customDepthMaterial = cellDepth;
  mesh.castShadow = true;
  mesh.receiveShadow = true;
  mesh.frustumCulled = false;
  mesh.count = 0;
  scene.add(mesh);
  return mesh;
}

function makeKnife(axis) {
  // Built along +X: blade from x=-3.7 to 2.7, handle beyond. Rotated for the z knife.
  const g = new THREE.Group();
  const steel = new THREE.MeshPhysicalMaterial({
    color: "#e6e8ea", metalness: 1, roughness: 0.22, envMapIntensity: 1.3,
  });
  const bladeShape = new THREE.Shape();
  // side profile: straight edge at y=0, spine at y=0.42, tapered tip at -x
  bladeShape.moveTo(-3.7, 0.0);
  bladeShape.lineTo(2.7, 0.0);
  bladeShape.lineTo(2.7, 0.34);
  bladeShape.lineTo(-3.2, 0.34);
  bladeShape.quadraticCurveTo(-3.6, 0.24, -3.7, 0.0);
  const blade = new THREE.Mesh(
    new THREE.ExtrudeGeometry(bladeShape, { depth: 0.03, bevelEnabled: true, bevelThickness: 0.006, bevelSize: 0.006, bevelSegments: 1 }),
    steel,
  );
  blade.position.z = -0.015;
  blade.castShadow = true;
  g.add(blade);
  const bolster = new THREE.Mesh(new THREE.CylinderGeometry(0.15, 0.15, 0.16, 32), steel);
  bolster.rotation.z = Math.PI / 2;
  bolster.position.set(2.78, 0.24, 0);
  bolster.castShadow = true;
  g.add(bolster);
  const handleMat = new THREE.MeshPhysicalMaterial({ color: "#141320", roughness: 0.42, clearcoat: 0.6, clearcoatRoughness: 0.2 });
  const handle = new THREE.Mesh(new THREE.CapsuleGeometry(0.16, 2.1, 8, 24), handleMat);
  handle.rotation.z = Math.PI / 2;
  handle.position.set(3.95, 0.24, 0);
  handle.castShadow = true;
  g.add(handle);
  const ringMat = new THREE.MeshPhysicalMaterial({ color: BRAND.glow, roughness: 0.3, emissive: BRAND.glow, emissiveIntensity: 0.35 });
  for (const x of [3.35, 3.55]) {
    const ring = new THREE.Mesh(new THREE.CylinderGeometry(0.168, 0.168, 0.07, 32), ringMat);
    ring.rotation.z = Math.PI / 2;
    ring.position.set(x, 0.24, 0);
    g.add(ring);
  }
  // Blade leans toward the camera so its face catches the light.
  const lean = new THREE.Group();
  lean.add(g);
  g.rotation.x = axis === "z" ? -0.34 : 0.1;
  const outer = new THREE.Group();
  outer.add(lean);
  if (axis === "z") outer.rotation.y = -Math.PI / 2; // blade along z, handle toward camera
  scene.add(outer);
  return outer;
}

async function build() {
  const wood = woodTexture();
  table = new THREE.Mesh(new THREE.PlaneGeometry(14, 14), new THREE.MeshStandardMaterial({ map: wood, roughness: 0.62, envMapIntensity: 0.35 }));
  table.rotation.x = -Math.PI / 2;
  table.receiveShadow = true;
  scene.add(table);

  glow = new THREE.Mesh(
    new THREE.PlaneGeometry(TILE * 1.55, TILE * 1.55),
    new THREE.MeshBasicMaterial({ map: glowRing(BRAND.glow, 512, 84, 30, 150), transparent: true, opacity: 0.55, depthWrite: false, toneMapped: false }),
  );
  glow.rotation.x = -Math.PI / 2;
  glow.position.y = 0.003;
  scene.add(glow);
  contact = new THREE.Mesh(
    new THREE.PlaneGeometry(TILE * 1.2, TILE * 1.2),
    new THREE.MeshBasicMaterial({ map: blurRect("#0b0a14", 512, 50, 16, 0.55), transparent: true, depthWrite: false }),
  );
  contact.rotation.x = -Math.PI / 2;
  contact.position.y = 0.005;
  scene.add(contact);

  cellMeshes.push(makeCellMesh(5), makeCellMesh(2), makeCellMesh(1));

  const logo = await logoCanvas(2048);
  fields = cellFields(logo);
  pix128 = pixelated(logo, 128, 2048);
  pix256 = pixelated(logo, 256, 2048);
  crisp = logo;

  decalCanvas = document.createElement("canvas");
  decalCanvas.width = decalCanvas.height = 2048;
  decalCtx = decalCanvas.getContext("2d");
  decalCtx.imageSmoothingEnabled = true;
  decalTex = new THREE.CanvasTexture(decalCanvas);
  decalTex.colorSpace = THREE.SRGBColorSpace;
  decalTex.anisotropy = 8;
  decal = new THREE.Mesh(
    new THREE.PlaneGeometry(TILE, TILE),
    new THREE.MeshPhysicalMaterial({
      map: decalTex, transparent: true, depthWrite: false, roughness: 0.34, clearcoat: 1, clearcoatRoughness: 0.07,
      envMapIntensity: 1.15, polygonOffset: true, polygonOffsetFactor: -2, polygonOffsetUnits: -2,
    }),
  );
  decal.rotation.x = -Math.PI / 2;
  decal.position.y = THICK + 0.0015;
  decal.receiveShadow = true;
  scene.add(decal);

  knifeV = makeKnife("z");
  knifeH = makeKnife("x");
}

// ---------- per-frame state ----------
const smooth = (a, b, x) => {
  const t = Math.min(1, Math.max(0, (x - a) / (b - a)));
  return t * t * (3 - 2 * t);
};
// After a cut the halves ease apart (critically damped, no overshoot in position)...
function spring(tau) {
  if (tau <= 0) return 0;
  const w = 15 * tau;
  return 1 - Math.exp(-w) * (1 + w);
}
// ...and the jelly wobbles in height as it lets go.
function wobble(tau) {
  if (tau <= 0) return 1;
  return 1 + 0.07 * Math.exp(-tau * 7) * Math.sin(tau * 24);
}
const gapFor = (pitch) => Math.min(0.05, pitch * 0.05);
const radiusFor = (hx, hz, hy) => Math.min(MAX_R, 0.9 * Math.min(hx, hz, hy), Math.max(hx, hz) * 0.42);

function cellMeshFor(n) {
  if (n <= 256) return 0;
  if (n <= 4096) return 1;
  return 2;
}

function writeCell(mesh, i, x, z, hx, hy, hz, r, rgb, o) {
  const m = mesh.instanceMatrix.array;
  const b = i * 16;
  m[b] = 1; m[b + 1] = 0; m[b + 2] = 0; m[b + 3] = 0;
  m[b + 4] = 0; m[b + 5] = 1; m[b + 6] = 0; m[b + 7] = 0;
  m[b + 8] = 0; m[b + 9] = 0; m[b + 10] = 1; m[b + 11] = 0;
  m[b + 12] = x; m[b + 13] = hy; m[b + 14] = z; m[b + 15] = 1;
  const sz = mesh.geometry.attributes.iSize.array;
  sz[i * 3] = hx; sz[i * 3 + 1] = hy; sz[i * 3 + 2] = hz;
  mesh.geometry.attributes.iRadius.array[i] = r;
  const c = mesh.instanceColor.array;
  c[i * 3] = rgb[o]; c[i * 3 + 1] = rgb[o + 1]; c[i * 3 + 2] = rgb[o + 2];
}

// A settled grid (between passes or before the first).
function layoutGrid(level, flatten = 0, squish = null) {
  const [cols, rows] = GRIDS[level];
  const n = cols * rows;
  const mesh = cellMeshes[cellMeshFor(n)];
  const px = TILE / cols, pz = TILE / rows;
  const gx = gapFor(px) * (1 - flatten), gz = gapFor(pz) * (1 - flatten);
  const hx = (px - gx) / 2, hz = (pz - gz) / 2;
  const f = fields[level];
  for (let r = 0; r < rows; r++) {
    for (let q = 0; q < cols; q++) {
      const i = r * cols + q;
      const x = -HALF + (q + 0.5) * px;
      const z = -HALF + (r + 0.5) * pz;
      let hy = THICK / 2;
      if (squish) hy *= squish(x, z);
      let rad = radiusFor(hx, hz, hy);
      if (n === 1) rad = MAX_R;
      rad *= 1 - flatten * 0.97;
      writeCell(mesh, i, x, z, hx, hy, hz, rad, f, i * 3);
    }
  }
  return { mesh, n };
}

// During a pass: every child cell interpolates from its parent's box to its own.
function layoutPass(pass, t) {
  const [c0, r0] = pass.from;
  const [c1, r1] = pass.to;
  const n = c1 * r1;
  const mesh = cellMeshes[cellMeshFor(n)];
  const kp = knifePos(pass, t);
  const fParent = fields[pass.k], fChild = fields[pass.k + 1];
  const p0x = TILE / c0, p0z = TILE / r0, p1x = TILE / c1, p1z = TILE / r1;
  const g0x = gapFor(p0x), g0z = gapFor(p0z), g1x = gapFor(p1x), g1z = gapFor(p1z);
  // Split time per parent line along the sweep axis (cut runs through the parent's middle).
  const parentsAlong = pass.axis === "x" ? c0 : r0;
  const pitchAlong = pass.axis === "x" ? p0x : p0z;
  const pTau = new Float32Array(parentsAlong);
  for (let a = 0; a < parentsAlong; a++) {
    const s = -HALF + (a + 0.5) * pitchAlong;
    pTau[a] = t - crossTime(pass, s);
  }
  const inside = Math.abs(kp) < HALF + 0.2;
  for (let r = 0; r < r1; r++) {
    for (let q = 0; q < c1; q++) {
      const i = r * c1 + q;
      const pq = pass.axis === "x" ? q >> 1 : q;
      const pr = pass.axis === "z" ? r >> 1 : r;
      const pIdx = pr * c0 + pq;
      const tau = pTau[pass.axis === "x" ? pq : pr];
      const p = spring(tau);
      // parent box
      const ax = -HALF + (pq + 0.5) * p0x, az = -HALF + (pr + 0.5) * p0z;
      const ahx = (p0x - g0x) / 2, ahz = (p0z - g0z) / 2;
      // child box
      const bx = -HALF + (q + 0.5) * p1x, bz = -HALF + (r + 0.5) * p1z;
      const bhx = (p1x - g1x) / 2, bhz = (p1z - g1z) / 2;
      const x = ax + (bx - ax) * p, z = az + (bz - az) * p;
      const hx = ahx + (bhx - ahx) * p, hz = ahz + (bhz - ahz) * p;
      // the blade presses the jelly as it passes
      let hy = (THICK / 2) * wobble(tau);
      if (inside) {
        const d = (pass.axis === "x" ? x : z) - kp;
        hy *= 1 - 0.09 * Math.exp(-(d * d) / 0.05);
      }
      let rad = radiusFor(hx, hz, hy);
      if (c0 * r0 === 1 && p === 0) rad = MAX_R;
      // colour flips to the child's value just after the cut
      const k = smooth(0, 0.12, tau);
      const o = i * 3, po = pIdx * 3;
      tmp[0] = fParent[po] + (fChild[o] - fParent[po]) * k;
      tmp[1] = fParent[po + 1] + (fChild[o + 1] - fParent[po + 1]) * k;
      tmp[2] = fParent[po + 2] + (fChild[o + 2] - fParent[po + 2]) * k;
      writeCell(mesh, i, x, z, hx, hy, hz, rad, tmp, 0);
    }
  }
  return { mesh, n };
}
const tmp = new Float32Array(3);

function showCells(active) {
  for (const m of cellMeshes) {
    if (m !== active.mesh) m.count = 0;
  }
  active.mesh.count = active.n;
  active.mesh.instanceMatrix.needsUpdate = true;
  active.mesh.instanceColor.needsUpdate = true;
  active.mesh.geometry.attributes.iSize.needsUpdate = true;
  active.mesh.geometry.attributes.iRadius.needsUpdate = true;
}

const KNIFE_Y = THICK * 0.42; // blade edge sits inside the jelly
function placeKnife(knife, pass, t) {
  if (!pass) {
    knife.visible = false;
    return;
  }
  knife.visible = true;
  const kp = knifePos(pass, t);
  if (pass.axis === "x") knife.position.set(kp, KNIFE_Y, 0.2);
  else knife.position.set(-0.2, KNIFE_Y, kp);
  // a hint of wrist: the blade rocks slightly as it travels
  const u = (t - pass.t0) / pass.d;
  knife.children[0].rotation.y = Math.sin(u * Math.PI) * 0.025 * passDir(pass.k);
}

function activePass(list, t) {
  for (const p of list) if (t >= p.t0 && t < p.t0 + p.d) return p;
  return null;
}

let decalState = "";
function drawDecal(t) {
  // Which texture is left of / behind the knife.
  const f0 = S.fine[0], f1 = S.fine[1];
  let lo, hi, pass;
  if (t < f0.t0) { lo = pix128; hi = null; }
  else if (t < f1.t0) { lo = pix128; hi = pix256; pass = f0; }
  else if (t < f1.t0 + f1.d) { lo = pix256; hi = crisp; pass = f1; }
  else { lo = crisp; hi = null; }
  let key2 = lo === pix128 ? "a" : lo === pix256 ? "b" : "c";
  let cut = null;
  if (hi && pass) {
    const kp = knifePos(pass, t);
    const dir = passDir(pass.k);
    const frac = (kp + HALF) / TILE; // 0..1 across the tile
    cut = { axis: pass.axis, frac, dir };
    key2 += `${pass.axis}${frac.toFixed(4)}`;
  }
  if (key2 === decalState) return;
  decalState = key2;
  const ctx = decalCtx, N = 2048;
  ctx.clearRect(0, 0, N, N);
  ctx.drawImage(lo, 0, 0);
  if (cut && cut.frac > 0) {
    const f = Math.min(1, Math.max(0, cut.frac));
    ctx.save();
    ctx.beginPath();
    // the region the knife has already passed
    if (cut.axis === "x") {
      if (cut.dir > 0) ctx.rect(0, 0, f * N, N);
      else ctx.rect(f * N, 0, N - f * N, N);
    } else {
      if (cut.dir > 0) ctx.rect(0, 0, N, f * N);
      else ctx.rect(0, f * N, N, N - f * N);
    }
    ctx.clip();
    ctx.clearRect(0, 0, N, N);
    ctx.drawImage(hi, 0, 0);
    ctx.restore();
  }
  decalTex.needsUpdate = true;
}

function poseCamera(t) {
  // Slow settle: a touch of drift during the cuts, a gentle push-in on the payoff.
  const push = smooth(S.settle - 0.6, DURATION - 0.4, t);
  const drift = Math.sin(t * 0.35) * 0.06;
  const dist = 11.2 - push * 0.9;
  const tilt = 0.36 + push * 0.04; // radians from straight down
  camera.position.set(drift, Math.cos(tilt) * dist, Math.sin(tilt) * dist + 0.25);
  camera.lookAt(0, 0, 0.18);
}

function poseAt(t) {
  poseCamera(t);
  // Highlights sweep across the gloss at the end.
  const sheen = smooth(S.settle - 0.2, S.settle + 2.6, t);
  scene.environmentRotation.set(0, -0.6 + sheen * 2.6 + t * 0.01, 0);

  const cellsPass = activePass(S.passes, t);
  const finePass = activePass(S.fine, t);
  const flatStart = S.flatten.t0;
  let cellsOn = true;
  if (t < S.passes[0].t0) {
    showCells(layoutGrid(0));
  } else if (cellsPass) {
    showCells(layoutPass(cellsPass, t));
  } else if (t < flatStart + S.flatten.d) {
    const fl = smooth(flatStart, flatStart + S.flatten.d, t);
    showCells(layoutGrid(LAST + 1, fl));
  } else {
    cellsOn = false;
  }

  if (cellsOn) {
    decal.visible = false;
  } else {
    // One flat slab carries the decal; its corners round off once the logo is crisp.
    const round = smooth(S.settle - 0.1, S.settle + 0.9, t);
    const slab = cellMeshes[0];
    for (const m of cellMeshes) if (m !== slab) m.count = 0;
    tmp[0] = tmp[1] = tmp[2] = 0;
    const navy = new THREE.Color(BRAND.tile);
    tmp[0] = navy.r; tmp[1] = navy.g; tmp[2] = navy.b;
    writeCell(slab, 0, 0, 0, HALF, THICK / 2, HALF, 0.006 + round * (MAX_R - 0.006), tmp, 0);
    slab.count = 1;
    slab.instanceMatrix.needsUpdate = true;
    slab.instanceColor.needsUpdate = true;
    slab.geometry.attributes.iSize.needsUpdate = true;
    slab.geometry.attributes.iRadius.needsUpdate = true;
    decal.visible = true;
    drawDecal(t);
  }

  // knives: one per axis, parked off-frame when idle
  const p = cellsPass || finePass;
  placeKnife(knifeV, p && p.axis === "x" ? p : null, t);
  placeKnife(knifeH, p && p.axis === "z" ? p : null, t);
}

// ---------- HyperFrames wiring ----------
const pixel = new Uint8Array(4);
function waitForGpu() {
  const gl = renderer.getContext();
  renderer.setRenderTarget(null);
  gl.readPixels(0, 0, 1, 1, gl.RGBA, gl.UNSIGNED_BYTE, pixel);
}

let shownTime = null;
async function setup() {
  await build();
  poseAt(0);
  await renderer.compileAsync(scene, camera);
  renderer.render(scene, camera);
  waitForGpu();
}

function draw(time) {
  if (time === shownTime) return;
  poseAt(time);
  renderer.render(scene, camera);
  waitForGpu();
  shownTime = time;
}

const ready = setup();
window.__hf = window.__hf || {};
window.__hf.buildReady = window.__hf.buildReady || {};
window.__hf.buildReady[READY_KEY] = ready;

let queue = ready;
window.addEventListener("hf-seek", (event) => {
  const { time } = event.detail;
  queue = queue.catch(() => {}).then(() => ready).then(() => draw(time));
  event.detail.waitUntil(queue);
});
