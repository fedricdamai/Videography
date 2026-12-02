// Render slideshow-carousel slides (one image + one block of text each) to PNGs.
//
//   node tools/carousel.mjs deck.json out_dir
//
// deck.json:
// {
//   "size": [1080, 1920],            // 1080x1920 TikTok photo mode, 1080x1350 Instagram 4:5
//   "font": "Inter, 'Helvetica Neue', Arial, sans-serif",
//   "weight": 800,
//   "highlight": "#FFE14D",          // colour for *starred* words; a slide can override it
//   "slides": [
//     { "image": "assets/persona-01.png", "text": "how I calm my brain\n*in 5 minutes*",
//       "style": "outline", "position": "top", "dim": 0.15 },
//     { "bg": "#F4EDE4", "text": "1. put your phone in another room", "style": "plain", "color": "#1C1C1C" }
//   ]
// }
//
// style: "outline" (white, black stroke), "box" (white rounded boxes per line, black text), "plain".
// position: "top", "middle", "bottom": always inside the 9:16 safe band all three apps leave clear
// (288-1248 px down, 120-888 px across on 1080x1920), scaled for other sizes.
// Image paths are relative to deck.json. Text uses \n for line breaks and *word* for the highlight.
import { createRequire } from "node:module";
import { readFileSync, mkdirSync } from "node:fs";
import { dirname, resolve, extname } from "node:path";

// require() finds the globally installed Playwright from any directory; a bare ESM import does not.
const { chromium } = createRequire(import.meta.url)("playwright");

const [deckPath, outDir] = process.argv.slice(2);
if (!deckPath || !outDir) {
  console.error("usage: node tools/carousel.mjs deck.json out_dir");
  process.exit(1);
}
const deck = JSON.parse(readFileSync(deckPath, "utf8"));
const [W, H] = deck.size ?? [1080, 1920];
const font = deck.font ?? "Inter, 'Helvetica Neue', Arial, sans-serif";
const weight = deck.weight ?? 800;
const highlight = deck.highlight ?? "#FFE14D";
const base = dirname(resolve(deckPath));
mkdirSync(outDir, { recursive: true });

// Safe band, from the 1080x1920 numbers, scaled to this canvas.
const sx = W / 1080, sy = H / 1920;
const safe = H === 1920 || H / W > 1.7
  ? { top: 288 * sy, bottom: 1248 * sy, left: 120 * sx, right: 888 * sx }
  : { top: H * 0.1, bottom: H * 0.82, left: W * 0.08, right: W * 0.92 };
const safeW = safe.right - safe.left;

const mime = { ".png": "image/png", ".jpg": "image/jpeg", ".jpeg": "image/jpeg", ".webp": "image/webp" };
const dataUri = (p) => {
  const abs = resolve(base, p);
  return `data:${mime[extname(abs).toLowerCase()] ?? "image/png"};base64,${readFileSync(abs).toString("base64")}`;
};
const esc = (s) => s.replace(/&/g, "&amp;").replace(/</g, "&lt;").replace(/>/g, "&gt;");
const markup = (text) =>
  esc(text).replace(/\*(.+?)\*/g, `<span class="hl">$1</span>`).split("\n").map((l) => `<span class="line">${l}</span>`).join("");

function html(slide) {
  const style = slide.style ?? "outline";
  const pos = slide.position ?? "top";
  const color = slide.color ?? (style === "box" ? "#111" : "#fff");
  const hl = slide.highlight ?? highlight;
  const anchor = pos === "top" ? `top:${safe.top}px` : pos === "bottom" ? `bottom:${H - safe.bottom}px` : `top:${(safe.top + safe.bottom) / 2}px;transform:translateY(-50%)`;
  const bg = slide.image
    ? `background:#000 url('${dataUri(slide.image)}') center/cover no-repeat;`
    : `background:${slide.bg ?? "#111"};`;
  const textCss = {
    outline: `color:${color};-webkit-text-stroke:${Math.round(10 * sx)}px #000;paint-order:stroke fill;`,
    box: `color:${color};`,
    plain: `color:${color};`,
  }[style];
  const lineCss = style === "box"
    ? `background:#fff;border-radius:${Math.round(14 * sx)}px;padding:${Math.round(6 * sy)}px ${Math.round(18 * sx)}px;margin:${Math.round(4 * sy)}px 0;-webkit-box-decoration-break:clone;`
    : "";
  return `<!doctype html><html><head><style>
  html,body{margin:0;width:${W}px;height:${H}px;overflow:hidden}
  .frame{position:relative;width:${W}px;height:${H}px;${bg}}
  .dim{position:absolute;inset:0;background:rgba(0,0,0,${slide.dim ?? 0})}
  .text{position:absolute;left:${safe.left}px;width:${safeW}px;${anchor};text-align:center;
        font-family:${font};font-weight:${weight};line-height:1.18;${textCss}}
  .line{display:table;margin-left:auto;margin-right:auto;${lineCss}}
  .hl{color:${style === "box" ? "#111" : hl};${style === "box" ? `background:${hl};border-radius:6px;padding:0 6px;` : ""}}
  </style></head><body><div class="frame"><div class="dim"></div>
  <div class="text" id="t">${markup(slide.text ?? "")}</div></div></body></html>`;
}

const browser = await chromium.launch();
const page = await browser.newPage({ viewport: { width: W, height: H }, deviceScaleFactor: 1 });
for (const [i, slide] of deck.slides.entries()) {
  await page.setContent(html(slide), { waitUntil: "load" });
  // Fit: largest size (max 84, min 40 at 1080 wide) whose block stays inside the safe width and a third of the band.
  await page.evaluate(({ maxPx, minPx, maxH }) => {
    const t = document.getElementById("t");
    for (let s = maxPx; s >= minPx; s -= 2) {
      t.style.fontSize = s + "px";
      const fits = [...t.querySelectorAll(".line")].every((l) => l.scrollWidth <= t.clientWidth + 1);
      if (fits && t.scrollHeight <= maxH) return;
    }
  }, { maxPx: Math.round((slide.size ?? 84) * sx), minPx: Math.round(40 * sx), maxH: (safe.bottom - safe.top) / (slide.position === "middle" ? 1.2 : 2.2) });
  const out = `${outDir}/slide-${String(i + 1).padStart(2, "0")}.png`;
  await page.screenshot({ path: out });
  console.log("wrote", out);
}
await browser.close();
