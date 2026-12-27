// ADI New Year 2027: an ember field drifts over the night sea; at midnight the embers gather
// into the ADI symbol. Code only. Everything visible is a pure function of the HyperFrames seek
// time; embers are computed in the vertex shader from time, so frames render in any order.
import * as THREE from "./lib/three.module.min.js";

const CFG = window.ADI_CFG;
const T = CFG.t, C = CFG.colors;
const W = 1920, H = 1080;

// Official symbol path, viewBox 143.3 x 231, and the kit gradient stops (#FE7109 -> #003BFF).
const SYMBOL =
  "M0.640192 117.48C-0.21137 116.077 -0.2114 114.319 0.640132 112.916L67.8723 2.12827C69.5929 -0.706839 73.7177 -0.706931 75.4384 2.12809L142.674 112.908C143.525 114.311 143.525 116.07 142.674 117.473L75.4382 228.26C73.7176 231.095 69.5927 231.095 67.8722 228.26L0.640192 117.48ZM111.062 121.911C112.846 118.973 110.724 115.219 107.28 115.219L36.0275 115.219C32.5828 115.219 30.461 118.973 32.2449 121.911L67.8724 180.594C69.5932 183.428 73.7171 183.428 75.4378 180.593L111.062 121.911ZM71.6552 152.977C64.7262 152.977 59.1084 147.366 59.1084 140.445C59.1091 133.525 64.7269 127.916 71.6552 127.916C78.5839 127.916 84.2013 133.525 84.2024 140.445C84.2024 147.366 78.5842 152.977 71.6552 152.977Z";
const CX = 71.65, CY = 115.5, SYM_H = 231;
const GRAD_ORANGE_Y = 141.128, GRAD_BLUE_Y = 37.394;

const clamp = (x, a = 0, b = 1) => Math.min(b, Math.max(a, x));
const ease = (p) => 0.5 - 0.5 * Math.cos(Math.PI * clamp(p));
const easeOut = (p) => 1 - Math.pow(1 - clamp(p), 3);
const D2R = Math.PI / 180;
function rng(seed) {
  let a = seed >>> 0;
  return () => {
    a = (a + 0x6d2b79f5) | 0;
    let t = Math.imul(a ^ (a >>> 15), 1 | a);
    t = (t + Math.imul(t ^ (t >>> 7), 61 | t)) ^ t;
    return ((t ^ (t >>> 14)) >>> 0) / 4294967296;
  };
}
const col = (hex) => new THREE.Color(hex);
// Raw sRGB values, unconverted, for shaders that must show the kit colours exactly.
const srgb = (hex) => new THREE.Vector3(parseInt(hex.slice(1, 3), 16) / 255, parseInt(hex.slice(3, 5), 16) / 255, parseInt(hex.slice(5, 7), 16) / 255);

function subpaths(d) {
  const toks = d.match(/[MCLZ]|-?\d*\.?\d+(?:e-?\d+)?/g);
  const out = []; let cur = null, i = 0, cmd = null;
  const num = () => parseFloat(toks[i++]);
  while (i < toks.length) {
    if (/[MCLZ]/.test(toks[i])) cmd = toks[i++];
    if (cmd === "M") { cur = []; out.push(cur); cur.push(["M", num(), num()]); cmd = "L"; }
    else if (cmd === "L") cur.push(["L", num(), num()]);
    else if (cmd === "C") cur.push(["C", num(), num(), num(), num(), num(), num()]);
    else if (cmd === "Z") cmd = null;
  }
  return out;
}
function toPath(sp, P, s) {
  const p = new P(); const X = (x) => (x - CX) * s, Y = (y) => -(y - CY) * s;
  for (const c of sp) {
    if (c[0] === "M") p.moveTo(X(c[1]), Y(c[2]));
    else if (c[0] === "L") p.lineTo(X(c[1]), Y(c[2]));
    else p.bezierCurveTo(X(c[1]), Y(c[2]), X(c[3]), Y(c[4]), X(c[5]), Y(c[6]));
  }
  p.closePath(); return p;
}

// ---------- shaders ----------
const GREY = `vec3 greyify(vec3 c, float g){ return mix(c, vec3(dot(c, vec3(0.299,0.587,0.114))), g); }`;
const POINT_FRAG = `
  uniform float uGrey;
  varying vec3 vCol; varying float vAlpha;
  ${GREY}
  void main(){
    vec2 c = gl_PointCoord - 0.5; float r2 = dot(c,c) * 4.0;
    float a = (exp(-r2 * 9.0) + 0.28 * exp(-r2 * 2.2)) * vAlpha;
    if (a < 0.002) discard;
    gl_FragColor = vec4(greyify(vCol, uGrey) * a, a);
  }`;

const EMBER_VERT = `
  uniform float uTime, uG0, uG1, uFade0, uFade1, uTrailDt, uTrailN, uField, uRise, uWind, uMirror, uPx, uPre;
  uniform vec3 uCenter, uHalf, uGCenter, uGHalf, uFwd, uEmber, uColA, uColB;
  uniform mat4 uSym;
  attribute vec3 aDir; attribute vec3 aTarget; attribute vec3 aSeed; attribute float aTrail; attribute float aColT;
  varying vec3 vCol; varying float vAlpha;
  float hash(float n){ return fract(sin(n) * 43758.5453123); }
  // aDir is the ember's start in a unit box over the sea; it rises and wanders on the breeze.
  vec3 drift(float t, bool field){
    vec3 base = field ? uCenter + aDir * uHalf : uGCenter + aDir * uGHalf;
    float r = uRise * (0.5 + aSeed.y);
    return base + vec3(sin(t * 0.6 + aSeed.z * 6.28) * 7.0 + uWind * t, r * t + sin(t * 1.3 + aSeed.x * 6.28) * 2.0, cos(t * 0.45 + aSeed.x * 6.28) * 7.0);
  }
  void main(){
    float tt = uTime + uPre;
    bool field = aSeed.y > 1.0 - uField;
    vec3 b = drift(tt, field);
    vec3 target = (uSym * vec4(aTarget, 1.0)).xyz;
    // Each ember starts its pull at its own moment and rises into place on a curved path.
    float dur = 1.0 + aSeed.z * 0.45;
    float g0 = uG0 + aSeed.x * (uG1 - uG0 - dur);
    float gq = field ? 0.0 : clamp((uTime - g0) / dur, 0.0, 1.0);
    float ge = gq * gq * (3.0 - 2.0 * gq);
    vec3 ctrl = mix(b, target, 0.5) + vec3((aSeed.z - 0.5) * 150.0, -50.0 - 50.0 * aSeed.x, 0.0);
    vec3 p = (1.0 - ge) * (1.0 - ge) * b + 2.0 * (1.0 - ge) * ge * ctrl + ge * ge * target;

    float flick = 0.6 + 0.4 * hash(aSeed.z * 911.0 + floor(uTime * 12.0 + aSeed.x * 7.0));
    float fieldBright = 0.62 + 0.4 * flick;
    // Dim as they pack together, so overlapping embers keep the kit colours instead of blowing out.
    float bright = mix(fieldBright, 0.42, smoothstep(0.6, 1.0, ge));
    float alpha = bright;
    if (!field) alpha *= 1.0 - smoothstep(uFade0, uFade1, uTime);
    else alpha *= 0.75;
    vec3 c = mix(uEmber, mix(uColA, uColB, aColT), smoothstep(0.8, 1.0, ge));
    float size = (field ? 3.4 : 3.8) * (0.8 + 0.4 * aSeed.z);
    if (uMirror > 0.5) {
      p.y = -p.y;
      p.x += sin(p.y * 0.08 + uTime * 2.2 + aSeed.z * 6.28) * 3.0;
      alpha *= 0.28;
    }
    vec4 mv = modelViewMatrix * vec4(p, 1.0);
    gl_Position = projectionMatrix * mv;
    gl_PointSize = max(1.4, size * uPx / -mv.z);
    vCol = c; vAlpha = alpha;
  }`;

// One soft sprite (flash, halo) driven by uniforms.
const GLOW_VERT = `
  uniform float uSize, uAlpha, uPx; uniform vec3 uColor;
  varying vec3 vCol; varying float vAlpha;
  void main(){
    vec4 mv = modelViewMatrix * vec4(position, 1.0);
    gl_Position = projectionMatrix * mv;
    gl_PointSize = uSize * uPx / -mv.z;
    vCol = uColor; vAlpha = uAlpha;
  }`;
const GLOW_FRAG = `
  uniform float uGrey; varying vec3 vCol; varying float vAlpha;
  ${GREY}
  void main(){
    vec2 c = gl_PointCoord - 0.5; float r2 = dot(c,c) * 4.0;
    float a = exp(-r2 * 3.5) * vAlpha;
    if (a < 0.002) discard;
    gl_FragColor = vec4(greyify(vCol, uGrey) * a, a);
  }`;

// Static-ish points: stars, shore lights and their reflections, smoke.
const FIELD_VERT = `
  uniform float uTime, uPx, uFlash, uWind, uBurstT;
  uniform vec3 uLit;
  attribute vec3 aCol; attribute vec4 aInfo; // x: size (m), y: base alpha, z: seed, w: kind (0 star, 1 light, 2 reflection, 3 smoke)
  varying vec3 vCol; varying float vAlpha; varying float vKind; varying float vSeed;
  float hash(float n){ return fract(sin(n) * 43758.5453123); }
  void main(){
    vec3 p = position; float a = aInfo.y; vec3 c = aCol; float kind = aInfo.w;
    if (kind < 0.5) { a *= 0.55 + 0.45 * hash(aInfo.z * 97.0 + floor(uTime * 8.0)); }
    else if (kind < 1.5) { a *= 0.85 + 0.15 * hash(aInfo.z * 31.0 + floor(uTime * 10.0)); }
    else if (kind < 2.5) { p.x += sin(uTime * 1.7 + aInfo.z * 40.0) * 6.0; a *= 0.6 + 0.4 * hash(aInfo.z * 53.0 + floor(uTime * 12.0)); }
    else {
      float tau = max(0.0, uTime - uBurstT);
      p += vec3(uWind * tau * 1.2, tau * 1.5, 0.0);
      float grow = smoothstep(0.0, 0.7, tau);
      a *= grow * step(uBurstT, uTime);
      c = mix(c, uLit, clamp(uFlash * 1.4, 0.0, 1.0));
    }
    vec4 mv = modelViewMatrix * vec4(p, 1.0);
    gl_Position = projectionMatrix * mv;
    float g = kind > 2.5 ? (0.8 + 0.4 * smoothstep(0.0, 4.0, uTime - uBurstT)) : 1.0;
    gl_PointSize = max(kind > 2.5 ? 2.0 : 1.2, aInfo.x * g * uPx / -mv.z);
    vCol = c; vAlpha = a; vKind = kind; vSeed = aInfo.z;
  }`;
const FIELD_FRAG = `
  uniform float uGrey;
  varying vec3 vCol; varying float vAlpha; varying float vKind; varying float vSeed;
  ${GREY}
  float h2(vec2 p){ return fract(sin(dot(p, vec2(12.9898, 78.233))) * 43758.5453); }
  float noise(vec2 p){ vec2 i = floor(p), f = fract(p); f = f*f*(3.0-2.0*f);
    return mix(mix(h2(i), h2(i+vec2(1,0)), f.x), mix(h2(i+vec2(0,1)), h2(i+vec2(1,1)), f.x), f.y); }
  void main(){
    vec2 c = gl_PointCoord - 0.5; float r2 = dot(c,c) * 4.0;
    float a;
    if (vKind > 2.5) {
      float n = noise(gl_PointCoord * 4.0 + vSeed * 10.0) * 0.6 + noise(gl_PointCoord * 9.0 - vSeed * 7.0) * 0.4;
      a = smoothstep(1.0, 0.1, r2) * (0.45 + 0.55 * n);
    } else {
      a = exp(-r2 * 7.0) + 0.2 * exp(-r2 * 2.0);
    }
    a *= vAlpha;
    if (a < 0.002) discard;
    gl_FragColor = vec4(greyify(vCol, uGrey) * a, a);
  }`;

const SKY_VERT = `varying vec3 vDir; void main(){ vDir = normalize(position); gl_Position = projectionMatrix * modelViewMatrix * vec4(position, 1.0); }`;
const SKY_FRAG = `
  uniform vec3 uNight, uHorizon, uFlashCol, uBurstDir; uniform float uFlash, uGrey;
  varying vec3 vDir;
  ${GREY}
  void main(){
    float e = vDir.y;
    vec3 c = mix(uHorizon, uNight, smoothstep(-0.01, 0.42, e));
    c += uHorizon * 0.5 * exp(-max(e, 0.0) * 45.0);
    float ang = max(dot(vDir, uBurstDir), 0.0);
    c += uFlashCol * uFlash * (0.32 * pow(ang, 90.0) + 0.07 * pow(ang, 8.0) + 0.015);
    gl_FragColor = vec4(greyify(c, uGrey), 1.0);
  }`;

const WATER_VERT = `varying vec3 vW; void main(){ vec4 w = modelMatrix * vec4(position, 1.0); vW = w.xyz; gl_Position = projectionMatrix * viewMatrix * w; }`;
const WATER_FRAG = `
  uniform vec3 uNear, uFar, uFlashCol, uSymCol; uniform float uFlash, uSymGlow, uBurstX, uTime, uGrey;
  varying vec3 vW;
  ${GREY}
  float h2(vec2 p){ return fract(sin(dot(p, vec2(12.9898, 78.233))) * 43758.5453); }
  float noise(vec2 p){ vec2 i = floor(p), f = fract(p); f = f*f*(3.0-2.0*f);
    return mix(mix(h2(i), h2(i+vec2(1,0)), f.x), mix(h2(i+vec2(0,1)), h2(i+vec2(1,1)), f.x), f.y); }
  void main(){
    float d = length(vW.xz);
    vec3 c = mix(uNear, uFar, pow(clamp(d / 420.0, 0.0, 1.0), 0.7));
    // Ripples: wave trains at uneven angles, broken up by noise, sharpened into glints.
    vec2 q = vW.xz;
    float n = noise(q * 0.045 + vec2(uTime * 0.12, 0.0)) * 0.6 + noise(q * 0.13 - vec2(0.0, uTime * 0.2)) * 0.4;
    float r = sin(dot(q, vec2(0.21, 0.97)) * 0.95 + n * 6.0 + uTime * 1.6)
            + sin(dot(q, vec2(-0.62, 0.78)) * 0.71 + n * 4.0 + uTime * 1.2)
            + sin(dot(q, vec2(0.93, 0.37)) * 0.53 - n * 5.0 + uTime * 0.9);
    float glint = pow(clamp(r / 3.0 * 0.5 + 0.5, 0.0, 1.0), 9.0) * smoothstep(0.35, 0.75, noise(q * 0.07 + 3.1));
    // Light from the sky falls on the water in a broad column under the symbol.
    float w = 30.0 + d * 0.35;
    float dx = vW.x - uBurstX * clamp(d / 700.0, 0.0, 1.0);
    float column = exp(-dx * dx / (w * w));
    c += uFlashCol * uFlash * (0.05 + column * (0.08 + 2.4 * glint));
    c += uSymCol * uSymGlow * column * (0.02 + 1.0 * glint);
    gl_FragColor = vec4(greyify(c, uGrey), 1.0);
  }`;

export function setup() {
  const vars = (window.__hyperframes && window.__hyperframes.getVariables && window.__hyperframes.getVariables()) || {};
  const grey = vars.look === "grey" ? 1 : 0;
  const R = rng(20270101);

  const canvas = document.getElementById("gl");
  canvas.width = W; canvas.height = H;
  const renderer = new THREE.WebGLRenderer({ canvas, antialias: true, preserveDrawingBuffer: true });
  renderer.setPixelRatio(1);
  renderer.setSize(W, H, false);
  renderer.outputColorSpace = THREE.SRGBColorSpace;
  renderer.toneMapping = THREE.ACESFilmicToneMapping;
  renderer.toneMappingExposure = 1.0;
  renderer.setClearColor(col(C.night));

  const scene = new THREE.Scene();
  const cam = new THREE.PerspectiveCamera(CFG.camera.fov1, W / H, 1, 20000);
  cam.position.set(0, CFG.camera.height, 0);
  cam.rotation.set(CFG.camera.pitchDeg * D2R, 0, 0);
  cam.updateMatrixWorld();

  // Place the symbol where the final camera sees it at the lockup's slot, at real scale.
  const S = CFG.symbol, d = S.distance, tanH = Math.tan((CFG.camera.fov1 / 2) * D2R);
  const ndcX = (S.screenX / W) * 2 - 1, ndcY = 1 - (S.screenY / H) * 2;
  const symPos = new THREE.Vector3(ndcX * d * tanH * (W / H), ndcY * d * tanH, -d).applyMatrix4(cam.matrixWorld);
  const worldH = (S.screenH / H) * 2 * d * tanH; // ~104 m
  const s = worldH / SYM_H;
  const fwd = new THREE.Vector3(0, 0, -1).applyQuaternion(cam.quaternion);

  const symRoot = new THREE.Group();
  symRoot.position.copy(symPos);
  symRoot.lookAt(cam.position);
  const turn = new THREE.Group();
  symRoot.add(turn);
  scene.add(symRoot);

  // ---------- sky, water ----------
  const burstDir = symPos.clone().sub(cam.position).normalize();
  const skyU = {
    uNight: { value: col(C.night) }, uHorizon: { value: col(C.horizon) }, uFlashCol: { value: col("#ff9a55") },
    uBurstDir: { value: burstDir }, uFlash: { value: 0 }, uGrey: { value: grey },
  };
  const sky = new THREE.Mesh(new THREE.SphereGeometry(9000, 48, 24),
    new THREE.ShaderMaterial({ uniforms: skyU, vertexShader: SKY_VERT, fragmentShader: SKY_FRAG, side: THREE.BackSide, depthWrite: false }));
  sky.renderOrder = -10;
  scene.add(sky);

  const waterU = {
    uNear: { value: col("#080206") }, uFar: { value: col("#22050e") }, uFlashCol: { value: col("#ff9a50") },
    uSymCol: { value: col("#ff8a3a") }, uFlash: { value: 0 }, uSymGlow: { value: 0 }, uBurstX: { value: symPos.x },
    uTime: { value: 0 }, uGrey: { value: grey },
  };
  const water = new THREE.Mesh(new THREE.PlaneGeometry(14000, 7000, 1, 1),
    new THREE.ShaderMaterial({ uniforms: waterU, vertexShader: WATER_VERT, fragmentShader: WATER_FRAG }));
  water.rotation.x = -Math.PI / 2;
  water.position.set(0, 0, -3450);
  water.renderOrder = -9;
  scene.add(water);

  // ---------- stars, shore lights, reflections, smoke ----------
  const E_WIND = CFG.embers.wind;
  const fp = [], fc = [], fi = [];
  const push = (x, y, z, c, size, alpha, kind) => { fp.push(x, y, z); fc.push(c.r, c.g, c.b); fi.push(size, alpha, R(), kind); };
  for (let i = 0; i < 170; i++) {
    const az = (R() - 0.5) * 1.4, el = (9 + R() * 50) * D2R, r = 8500;
    push(Math.sin(az) * Math.cos(el) * r, Math.sin(el) * r, -Math.cos(az) * Math.cos(el) * r, col("#ffeedd"), 6 + R() * 7, 0.12 + R() * 0.3, 0);
  }
  const warm = [col("#ffcf8a"), col("#ffb060"), col("#fff1d6"), col("#ff8f3a")];
  for (let i = 0; i < 260; i++) {
    const cluster = Math.floor(R() * 7);
    const x = -2600 + cluster * 780 + (R() - 0.5) * 520, z = -2600 - R() * 400, y = 1 + Math.pow(R(), 3) * 30;
    const c = warm[Math.floor(R() * warm.length)], sz = 4 + R() * 5, a = 0.5 + R() * 0.5;
    push(x, y, z, c, sz, a, 1);
    for (let k = 1; k <= 5; k++) push(x, 0, z + k * 95, c, sz * 0.9, a * 0.22 * (1 - k / 6), 2);
  }
  const fg = new THREE.BufferGeometry();
  fg.setAttribute("position", new THREE.Float32BufferAttribute(fp, 3));
  fg.setAttribute("aCol", new THREE.Float32BufferAttribute(fc, 3));
  fg.setAttribute("aInfo", new THREE.Float32BufferAttribute(fi, 4));
  const fieldU = {
    uTime: { value: 0 }, uPx: { value: 1 }, uFlash: { value: 0 }, uWind: { value: E_WIND }, uBurstT: { value: 99 },
    uLit: { value: col("#ff8c48") }, uGrey: { value: grey },
  };
  const additive = { blending: THREE.CustomBlending, blendSrc: THREE.OneFactor, blendDst: THREE.OneFactor, depthTest: false, depthWrite: false, transparent: true };
  const field = new THREE.Points(fg, new THREE.ShaderMaterial({ uniforms: fieldU, vertexShader: FIELD_VERT, fragmentShader: FIELD_FRAG, ...additive }));
  field.frustumCulled = false; field.renderOrder = 1;
  scene.add(field);

  // ---------- embers: start positions, symbol targets ----------
  const E = CFG.embers, N = E.count, M = E.trail;
  const probe = document.createElement("canvas").getContext("2d");
  const path = new Path2D(SYMBOL);
  const inside = (x, y) => probe.isPointInPath(path, x, y, "evenodd");
  const targets = [];
  while (targets.length < N) {
    const x = R() * 143.3, y = R() * 231;
    if (!inside(x, y)) continue;
    const edge = !inside(x + 2.2, y) || !inside(x - 2.2, y) || !inside(x, y + 2.2) || !inside(x, y - 2.2);
    if (!edge && R() > 0.42) continue;
    targets.push([x, y]);
  }
  const depth = (18 / 300) * worldH;
  const aDir = [], aTarget = [], aSeed = [], aTrail = [], aColT = [];
  for (let i = 0; i < N; i++) {
    const dir = [R() * 2 - 1, R() * 2 - 1, R() * 2 - 1];
    const [tx, ty] = targets[i];
    const tz = R() < 0.7 ? depth / 2 + 0.5 : (R() - 0.5) * depth;
    const tgt = [(tx - CX) * s, -(ty - CY) * s, tz];
    const seed = [R(), R(), R()];
    const ct = clamp((GRAD_ORANGE_Y - ty) / (GRAD_ORANGE_Y - GRAD_BLUE_Y));
    for (let j = 0; j < M; j++) { aDir.push(...dir); aTarget.push(...tgt); aSeed.push(...seed); aTrail.push(j); aColT.push(ct); }
  }
  const pg = new THREE.BufferGeometry();
  pg.setAttribute("position", new THREE.Float32BufferAttribute(new Float32Array(N * M * 3), 3));
  pg.setAttribute("aDir", new THREE.Float32BufferAttribute(aDir, 3));
  pg.setAttribute("aTarget", new THREE.Float32BufferAttribute(aTarget, 3));
  pg.setAttribute("aSeed", new THREE.Float32BufferAttribute(aSeed, 3));
  pg.setAttribute("aTrail", new THREE.Float32BufferAttribute(aTrail, 1));
  pg.setAttribute("aColT", new THREE.Float32BufferAttribute(aColT, 1));
  const ember = [0, 1].map((mirror) => {
    const u = {
      uTime: { value: 0 }, uG0: { value: T.gather0 }, uG1: { value: T.gather1 },
      uFade0: { value: T.fade0 }, uFade1: { value: T.fade1 }, uTrailDt: { value: E.trailDt }, uTrailN: { value: M },
      uField: { value: E.field }, uRise: { value: E.rise }, uWind: { value: E.wind }, uMirror: { value: mirror }, uPx: { value: 1 },
      uCenter: { value: new THREE.Vector3(symPos.x * 0.4, E.top / 2, symPos.z) }, uPre: { value: T.preroll },
      uGCenter: { value: new THREE.Vector3(symPos.x, symPos.y - 60, symPos.z) }, uGHalf: { value: new THREE.Vector3(320, 130, 220) },
      uHalf: { value: new THREE.Vector3(E.halfWidth, E.top / 2, E.halfDepth) }, uFwd: { value: fwd },
      uEmber: { value: col(C.ember) }, uColA: { value: srgb(C.kitOrange) }, uColB: { value: srgb(C.kitBlue) },
      uSym: { value: new THREE.Matrix4() }, uGrey: { value: grey },
    };
    const m = new THREE.Points(pg, new THREE.ShaderMaterial({ uniforms: u, vertexShader: EMBER_VERT, fragmentShader: POINT_FRAG, ...additive }));
    m.frustumCulled = false; m.renderOrder = 3; scene.add(m); return u;
  });

  // ---------- flashes and halo ----------
  const glow = (pos, color) => {
    const g = new THREE.BufferGeometry();
    g.setAttribute("position", new THREE.Float32BufferAttribute([pos.x, pos.y, pos.z], 3));
    const u = { uSize: { value: 100 }, uAlpha: { value: 0 }, uPx: { value: 1 }, uColor: { value: col(color) }, uGrey: { value: grey } };
    const m = new THREE.Points(g, new THREE.ShaderMaterial({ uniforms: u, vertexShader: GLOW_VERT, fragmentShader: GLOW_FRAG, ...additive }));
    m.frustumCulled = false; m.renderOrder = 4; scene.add(m); return u;
  };
  const halo = glow(symPos.clone().addScaledVector(fwd, 8), "#ff7a2a");

  // ---------- the glass symbol ----------
  const sp = subpaths(SYMBOL);
  const outer = toPath(sp[0], THREE.Shape, s); outer.holes.push(toPath(sp[1], THREE.Path, s));
  const dot = toPath(sp[2], THREE.Shape, s);
  const geo = new THREE.ExtrudeGeometry([outer, dot], {
    depth, bevelEnabled: true, bevelThickness: depth * 0.32, bevelSize: depth * 0.2, bevelOffset: -depth * 0.2, bevelSegments: 6, curveSegments: 40,
  });
  geo.translate(0, 0, -depth / 2);
  const pos = geo.attributes.position, uv = new Float32Array(pos.count * 2);
  for (let i = 0; i < pos.count; i++) {
    const ysvg = CY - pos.getY(i) / s;
    uv[i * 2] = 0.5; uv[i * 2 + 1] = clamp((GRAD_ORANGE_Y - ysvg) / (GRAD_ORANGE_Y - GRAD_BLUE_Y));
  }
  geo.setAttribute("uv", new THREE.BufferAttribute(uv, 2));
  geo.computeVertexNormals();
  // Glass made of light: the face shows the kit gradient exactly (mixed in sRGB like the SVG,
  // not tone mapped), the bevels catch a bright rim, and one sheen crosses the face on landing.
  const symU = {
    uA: { value: srgb(C.kitOrange) }, uB: { value: srgb(C.kitBlue) },
    uOpacity: { value: 0 }, uSheen: { value: -2 }, uSize: { value: worldH }, uGrey: { value: grey },
  };
  const mat = new THREE.ShaderMaterial({
    uniforms: symU, transparent: true, toneMapped: false,
    vertexShader: `
      varying vec2 vUv; varying vec3 vN; varying vec3 vV; varying vec3 vL;
      void main(){
        vUv = uv; vL = position;
        vec4 wp = modelMatrix * vec4(position, 1.0);
        vN = normalize(mat3(modelMatrix) * normal); vV = normalize(cameraPosition - wp.xyz);
        gl_Position = projectionMatrix * viewMatrix * wp;
      }`,
    fragmentShader: `
      uniform vec3 uA, uB; uniform float uOpacity, uSheen, uSize, uGrey;
      varying vec2 vUv; varying vec3 vN; varying vec3 vV; varying vec3 vL;
      ${GREY}
      void main(){
        vec3 g = mix(uA, uB, vUv.y);
        float facing = abs(dot(normalize(vN), normalize(vV)));
        float rim = pow(1.0 - facing, 2.2);
        vec3 c = mix(g, vec3(1.0, 0.96, 0.9), clamp(rim * 0.9, 0.0, 0.85));
        float diag = (vL.x * 0.6 + vL.y * 0.8) / uSize;
        c += vec3(1.0, 0.95, 0.9) * exp(-pow((diag - uSheen) * 7.0, 2.0)) * 0.28 * step(0.9, facing);
        gl_FragColor = vec4(greyify(c, uGrey), uOpacity);
      }`,
  });
  const symbol = new THREE.Mesh(geo, mat);
  turn.add(symbol);

  // ---------- one frame ----------
  function renderAt(t) {
    const p = ease(t / T.camEnd);
    cam.fov = CFG.camera.fov0 + (CFG.camera.fov1 - CFG.camera.fov0) * p;
    cam.updateProjectionMatrix();
    const px = H / (2 * Math.tan((cam.fov / 2) * D2R));

    // Symbol: appears inside the gathered embers, upright and facing us (never rotated).
    const a = clamp((t - T.solid0) / 0.35);
    symbol.visible = t >= T.solid0;
    symU.uOpacity.value = a;
    const landK = t >= T.land ? Math.exp(-(t - T.land) * 3.0) : a;
    symU.uSheen.value = -1.2 + 2.4 * clamp((t - T.sheen) / 0.9);
    turn.scale.setScalar(0.98 + 0.02 * easeOut(a));
    symRoot.updateMatrixWorld(true);

    const g = clamp((t - T.gather0) / (T.gather1 - T.gather0));
    const glowK = 0.35 * Math.sin(Math.PI * g) + (t >= T.solid0 ? 0.2 + 0.45 * landK : 0);
    skyU.uFlash.value = glowK * 0.8;
    waterU.uFlash.value = 0.12 + glowK;
    waterU.uSymGlow.value = t >= T.solid0 ? 0.35 + 0.6 * landK : 0;
    waterU.uTime.value = t;
    fieldU.uTime.value = t; fieldU.uPx.value = px; fieldU.uFlash.value = glowK;
    for (const u of ember) { u.uTime.value = t; u.uPx.value = px; u.uSym.value.copy(turn.matrixWorld); }
    halo.uPx.value = px; halo.uSize.value = 260;
    halo.uAlpha.value = t >= T.solid0 ? (0.14 + 0.3 * landK) * a : 0;

    renderer.render(scene, cam);
  }

  window.addEventListener("hf-seek", (e) => renderAt(e.detail.time));
  renderAt(0);
  return renderer.compileAsync(scene, cam).then(() => renderAt(0));
}
