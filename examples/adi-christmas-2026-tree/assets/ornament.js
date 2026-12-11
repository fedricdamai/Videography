// The ADI ornament: the official ADI symbol (path and gradient from the brand kit, unaltered
// in outline and colour) made into a glossy hanging decoration, plus the camera that finds it.
// Everything is a pure function of time t, drawn on HyperFrames' hf-seek.
import * as THREE from "./lib/three.module.min.js";

// Official symbol path, viewBox 143.3 x 231 (from ADI_Logo+Symbol_White FullColor.svg).
const SYMBOL =
  "M0.640192 117.48C-0.21137 116.077 -0.2114 114.319 0.640132 112.916L67.8723 2.12827C69.5929 -0.706839 73.7177 -0.706931 75.4384 2.12809L142.674 112.908C143.525 114.311 143.525 116.07 142.674 117.473L75.4382 228.26C73.7176 231.095 69.5927 231.095 67.8722 228.26L0.640192 117.48ZM111.062 121.911C112.846 118.973 110.724 115.219 107.28 115.219L36.0275 115.219C32.5828 115.219 30.461 118.973 32.2449 121.911L67.8724 180.594C69.5932 183.428 73.7171 183.428 75.4378 180.593L111.062 121.911ZM71.6552 152.977C64.7262 152.977 59.1084 147.366 59.1084 140.445C59.1091 133.525 64.7269 127.916 71.6552 127.916C78.5839 127.916 84.2013 133.525 84.2024 140.445C84.2024 147.366 78.5842 152.977 71.6552 152.977Z";
const CX = 71.65, CY = 115.5, SYM_H = 231;
const GRAD_ORANGE_Y = 141.128, GRAD_BLUE_Y = 37.394; // kit gradient stops (#FE7109 -> #003BFF)

// Thread, cap and symbol sizes in source pixels (the footage's 3840x2160 space).
const SYM_PX = 300, THREAD = 70, CAP = 24, DEPTH = 34;
export const HANG_TO_CENTRE = THREAD + CAP + SYM_PX / 2; // attach point -> symbol centre
const CANVAS_W = 700, CANVAS_H = 1000, ATTACH_X = 350, ATTACH_Y = 180;

function subpaths(d) {
  const toks = d.match(/[MCLZ]|-?\d*\.?\d+(?:e-?\d+)?/g);
  const out = []; let cur = null, i = 0, cmd = null;
  const num = () => parseFloat(toks[i++]);
  while (i < toks.length) {
    if (/[MCLZ]/.test(toks[i])) cmd = toks[i++];
    if (cmd === "M") { cur = []; out.push(cur); cur.push(["M", num(), num()]); cmd = "L"; }
    else if (cmd === "L") cur.push(["L", num(), num()]);
    else if (cmd === "C") cur.push(["C", num(), num(), num(), num(), num(), num()]);
    else if (cmd === "Z") { cmd = null; }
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

export function setup(cfg) {
  const { W, H, k0, c0, k1, offset, track, LAND } = cfg;
  const worlds = [...document.querySelectorAll(".world")];
  const canvas = document.getElementById("ornament");
  canvas.width = CANVAS_W; canvas.height = CANVAS_H;

  const renderer = new THREE.WebGLRenderer({ canvas, alpha: true, antialias: true, preserveDrawingBuffer: true });
  renderer.setPixelRatio(1);
  renderer.setSize(CANVAS_W, CANVAS_H, false);
  renderer.setClearColor(0x000000, 0);
  renderer.toneMapping = THREE.ACESFilmicToneMapping;
  renderer.toneMappingExposure = 1.0;

  const scene = new THREE.Scene();
  const cam = new THREE.PerspectiveCamera(10, CANVAS_W / CANVAS_H, 100, 20000);
  cam.position.set(0, 0, (CANVAS_H / 2) / Math.tan(THREE.MathUtils.degToRad(5)));
  // Lit like the room: a dark space, warm fairy lights low right and above left, a cool bounce.
  scene.add(new THREE.AmbientLight(0xffe2c4, 0.06));
  const key = new THREE.DirectionalLight(0xffc27a, 1.5); key.position.set(-1, 1.4, 1.2); scene.add(key);
  const lamp = new THREE.DirectionalLight(0xffb060, 2.6); lamp.position.set(1.4, -0.9, 0.9); scene.add(lamp);
  const rim = new THREE.DirectionalLight(0xff7a2a, 2.2); rim.position.set(-1.2, 0.3, -1); scene.add(rim);
  const fill = new THREE.DirectionalLight(0x8fa4ff, 0.2); fill.position.set(0.3, 0.2, 1); scene.add(fill);

  // Kit gradient as a texture, mapped by height exactly as the SVG gradient is.
  const g = document.createElement("canvas"); g.width = 4; g.height = 256;
  const gc = g.getContext("2d"); const lg = gc.createLinearGradient(0, 256, 0, 0);
  lg.addColorStop(0, "#FE7109"); lg.addColorStop(1, "#003BFF"); gc.fillStyle = lg; gc.fillRect(0, 0, 4, 256);
  const grad = new THREE.CanvasTexture(g); grad.colorSpace = THREE.SRGBColorSpace;

  const s = SYM_PX / SYM_H;
  const sp = subpaths(SYMBOL);
  const outer = toPath(sp[0], THREE.Shape, s); outer.holes.push(toPath(sp[1], THREE.Path, s));
  const dot = toPath(sp[2], THREE.Shape, s);
  const geo = new THREE.ExtrudeGeometry([outer, dot], {
    depth: DEPTH, bevelEnabled: true, bevelThickness: 11, bevelSize: 7, bevelOffset: -7, bevelSegments: 8, curveSegments: 48,
  });
  geo.translate(0, 0, -DEPTH / 2);
  const pos = geo.attributes.position, uv = new Float32Array(pos.count * 2);
  for (let i = 0; i < pos.count; i++) {
    const ysvg = CY - pos.getY(i) / s;
    uv[i * 2] = 0.5; uv[i * 2 + 1] = Math.min(1, Math.max(0, (GRAD_ORANGE_Y - ysvg) / (GRAD_ORANGE_Y - GRAD_BLUE_Y)));
  }
  geo.setAttribute("uv", new THREE.BufferAttribute(uv, 2));
  geo.computeVertexNormals();
  const glossy = new THREE.MeshPhysicalMaterial({
    map: grad, emissiveMap: grad, emissive: 0xffffff, emissiveIntensity: 0.1,
    metalness: 0.25, roughness: 0.3, clearcoat: 1, clearcoatRoughness: 0.04, envMapIntensity: 2.4,
  });
  const symbol = new THREE.Mesh(geo, glossy);
  symbol.position.y = -HANG_TO_CENTRE;

  const silver = new THREE.MeshStandardMaterial({ color: 0xd9d2c8, metalness: 1, roughness: 0.32, envMapIntensity: 1.2 });
  const capMesh = new THREE.Mesh(new THREE.CylinderGeometry(10, 12, CAP, 32), silver);
  capMesh.position.y = -THREAD - CAP / 2;
  const ring = new THREE.Mesh(new THREE.TorusGeometry(6, 1.6, 12, 32), silver);
  ring.position.y = -THREAD + 3;
  // Thread: fades out upward into the dark under the gold ornament it hangs behind.
  const t = document.createElement("canvas"); t.width = 2; t.height = 128;
  const tc = t.getContext("2d"); const tg = tc.createLinearGradient(0, 0, 0, 128);
  tg.addColorStop(0, "rgba(200,170,110,0)"); tg.addColorStop(0.55, "rgba(200,170,110,0.75)"); tg.addColorStop(1, "rgba(200,170,110,0.9)");
  tc.fillStyle = tg; tc.fillRect(0, 0, 2, 128);
  const threadTex = new THREE.CanvasTexture(t); threadTex.colorSpace = THREE.SRGBColorSpace;
  const thread = new THREE.Mesh(new THREE.PlaneGeometry(2.4, THREAD + 6), new THREE.MeshBasicMaterial({ map: threadTex, transparent: true, depthWrite: false }));
  thread.position.y = -(THREAD + 6) / 2 + 6;

  const twist = new THREE.Group(); twist.add(symbol, capMesh, ring, thread);
  const pivot = new THREE.Group(); pivot.add(twist);
  pivot.position.set(0, CANVAS_H / 2 - ATTACH_Y, 0);
  scene.add(pivot);

  const ready = new Promise((resolve) => {
    new THREE.TextureLoader().load("assets/env/tree-env.jpg", (tex) => {
      tex.mapping = THREE.EquirectangularReflectionMapping; tex.colorSpace = THREE.SRGBColorSpace;
      const pm = new THREE.PMREMGenerator(renderer);
      scene.environment = pm.fromEquirectangular(tex).texture;
      tex.dispose(); pm.dispose();
      renderer.compileAsync(scene, cam).then(resolve);
    });
  });

  const n = track.length, fps = 30;
  function hang(time) {
    const f = Math.min(n - 1, Math.max(0, time * fps)), i = Math.floor(f), a = f - i, b = track[Math.min(n - 1, i + 1)];
    return [track[i][1] + (b[1] - track[i][1]) * a, track[i][2] + (b[2] - track[i][2]) * a];
  }
  const ease = (p) => 0.5 - 0.5 * Math.cos(Math.PI * p); // sine.inOut
  const D2R = Math.PI / 180;

  function renderAt(time) {
    const [hx, hy] = hang(time);
    // Camera: glide from the opening view to the landing, then stay locked on the ornament.
    const p = ease(Math.min(1, Math.max(0, time / LAND)));
    const k = k0 + (k1 - k0) * p;
    const lx = hx + offset[0], ly = hy + HANG_TO_CENTRE + offset[1];
    const cxs = c0[0] + (lx - c0[0]) * p, cys = c0[1] + (ly - c0[1]) * p;
    const x = -(cxs - W / (2 * k)) * k, y = -(cys - H / (2 * k)) * k;
    for (const w of worlds) w.style.transform = `translate(${x}px, ${y}px) scale(${k})`;
    canvas.style.transform = `translate(${hx - ATTACH_X}px, ${hy - ATTACH_Y}px)`;
    // The ornament swings a little on its thread and turns, settling to face the camera.
    pivot.rotation.z = 2.2 * D2R * Math.sin((2 * Math.PI * time) / 2.3 + 0.6);
    twist.rotation.y = (40 * Math.sin((2 * Math.PI * time) / 4.4 + 1.3) * Math.exp(-time / 2.4) + 4 * Math.sin((2 * Math.PI * time) / 3.1)) * D2R;
    renderer.render(scene, cam);
  }
  window.addEventListener("hf-seek", (e) => renderAt(e.detail.time));
  renderAt(0);
  return ready.then(() => renderAt(0));
}
