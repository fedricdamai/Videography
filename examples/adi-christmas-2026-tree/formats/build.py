"""Writes the three root files from one template: index.html (16:9 master),
formats/vertical.html (9:16) and formats/portrait.html (4:5 still).

One continuous move: the camera starts wide on the tree and glides up and right,
past the red bauble, to an ADI ornament hanging among the real ones. The ornament
is a 3D object (assets/ornament.js) built from the official ADI symbol; it hangs
from a point tracked in the footage (formats/track.json, from tools/track.py), so
it stays on its branch while the shot drifts. The tree falls soft, the ADI wordmark
wipes out beside the ornament, then the greeting lands on the music's final chord.

The 4K footage sits in a "world" box at its native 3840x2160; the camera is a
transform on that box, set per frame by assets/ornament.js. Run from the root:
    python3 formats/build.py && ./grade.sh
Edits made in Studio to index.html are overwritten by this script."""

import json, math

LENGTH, LAND = 9.0, 4.4
SRC_W, SRC_H = 3840, 2160
SYM_PX, HANG_TO_CENTRE = 300, 70 + 24 + 150  # must match assets/ornament.js
LOCKUP_W, LOCKUP_H, SYM_CX = 678, 231, 71.65  # official lockup SVG

# path: (width, height, label, start zoom, start centre (source px), end zoom, ornament centre y on screen)
# The ornament's x is placed so the ornament plus wordmark read as the lockup, centred.
FORMATS = {
    "index.html": (1920, 1080, "16:9", 0.75, (1300, 1400), 0.85, 345),
    "formats/vertical.html": (1080, 1920, "9:16", 0.92, (1300, 1100), 0.95, 880),
    "formats/portrait.html": (1080, 1350, "4:5", 0.70, (1300, 1100), 0.75, 530),
}
TRACK = json.load(open("formats/track.json"))


def page(w, h, label, k0, c0, k1, cy):
    hs = SYM_PX * k1                                        # ornament height on screen at landing
    cx = w / 2 - (LOCKUP_W / 2 - SYM_CX) / LOCKUP_H * hs    # centres the whole lockup
    off = ((w / 2 - cx) / k1, (h / 2 - cy) / k1)
    # The camera must never show past the footage's edge, at any frame.
    for t, hx, hy in TRACK:
        p = 0.5 - 0.5 * math.cos(math.pi * min(1, t / LAND))
        k = k0 + (k1 - k0) * p
        lx, ly = hx + off[0], hy + HANG_TO_CENTRE + off[1]
        ccx, ccy = c0[0] + (lx - c0[0]) * p, c0[1] + (ly - c0[1]) * p
        ox, oy = ccx - w / (2 * k), ccy - h / (2 * k)
        assert ox >= 0 and oy >= 0 and ox + w / k <= SRC_W and oy + h / k <= SRC_H, (label, t, ox, oy, k)
    word_left, word_top = cx - SYM_CX / LOCKUP_H * hs, cy - hs / 2
    word_w = hs * LOCKUP_W / LOCKUP_H
    cfg = json.dumps({"W": w, "H": h, "k0": k0, "c0": c0, "k1": k1, "offset": [round(off[0], 2), round(off[1], 2)], "LAND": LAND, "track": TRACK}, separators=(",", ":"))
    return f"""<!doctype html>
<html lang="en">
  <head>
    <meta charset="UTF-8" />
    <meta name="viewport" content="width={w}, height={h}" />
    <title>ADI: Merry Christmas 2026 ({label})</title>
    <script src="https://cdn.jsdelivr.net/npm/gsap@3.15.0/dist/gsap.min.js"></script>
    <style>
      * {{ margin: 0; padding: 0; box-sizing: border-box; }}
      html, body {{ width: {w}px; height: {h}px; overflow: hidden; background: #2b0009; }}
      #root {{ position: relative; width: 100%; height: 100%; overflow: hidden; }}
      /* The scene at native source size; the camera is the transform on it. */
      .world {{ position: absolute; left: 0; top: 0; width: {SRC_W}px; height: {SRC_H}px; transform-origin: 0 0; }}
      #world {{ z-index: 1; }}
      #tree {{ position: absolute; inset: 0; width: 100%; height: 100%; object-fit: cover; }}
      /* Elegant Burgundy settles over the defocused tree; its lights keep glowing through. */
      #wash {{ position: absolute; inset: 0; z-index: 2; background: radial-gradient(ellipse 90% 80% at 50% 45%, rgba(62, 0, 13, 0.3) 0%, rgba(43, 0, 9, 0.78) 100%); }}
      #lworld {{ z-index: 3; pointer-events: none; }}
      #ornament {{ position: absolute; left: 0; top: 0; width: 700px; height: 1000px; }}
      /* The official lockup, unaltered; only its wordmark shows, beside the ornament. */
      #word {{ position: absolute; z-index: 4; left: {word_left:.1f}px; top: {word_top:.1f}px; width: {word_w:.1f}px; height: {hs:.1f}px; clip-path: inset(0 0% 0 22.5%); }}
      #greeting {{ z-index: 20; }}
    </style>
  </head>
  <body>
    <div id="root" data-composition-id="main" data-start="0" data-duration="{LENGTH}" data-width="{w}" data-height="{h}">
      <div id="world" class="world">
        <video id="tree" class="clip" src="assets/footage/tree.mp4" data-start="0" data-duration="{LENGTH}" data-track-index="0" muted playsinline style="--hf-color-grading-blur: 0"></video>
      </div>
      <div id="wash" data-layout-ignore></div>
      <div id="lworld" class="world" data-layout-ignore>
        <canvas id="ornament"></canvas>
      </div>
      <img id="word" src="assets/logo/adi-white-fullcolor.svg" alt="ADI" data-layout-allow-overflow />
      <div
        id="greeting"
        data-composition-id="greeting"
        data-composition-src="compositions/greeting.html"
        data-start="0"
        data-duration="{LENGTH}"
        data-track-index="1"
        data-track-kind="graphics"
        data-width="{w}"
        data-height="{h}"
      ></div>
      <audio id="music" class="clip" src="assets/audio/music.m4a" data-start="0" data-duration="{LENGTH}" data-track-index="2" data-volume="1"></audio>
    </div>
    <script>
      window.__timelines = window.__timelines || {{}};
      const tl = gsap.timeline({{ paused: true }});
      // Rack focus: the tree falls soft around the ornament (blur is the footage treatment's own).
      tl.to("#tree", {{ "--hf-color-grading-blur": 0.8, duration: 1.0, ease: "power2.inOut" }}, 3.7);
      tl.fromTo("#wash", {{ opacity: 0 }}, {{ opacity: 1, duration: 1.0, ease: "power2.inOut" }}, 3.8);
      // On the beat, the wordmark wipes out beside the ornament: the ADI logo.
      tl.fromTo("#word", {{ clipPath: "inset(0 100% 0 22.5%)", opacity: 0 }}, {{ clipPath: "inset(0 0% 0 22.5%)", opacity: 1, duration: 0.8, ease: "expo.out" }}, 4.5);
      tl.set({{}}, {{}}, {LENGTH - 0.01});
      window.__timelines["main"] = tl;
    </script>
    <script type="module">
      import {{ setup }} from "./assets/ornament.js";
      window.__hf = window.__hf || {{}};
      window.__hf.buildReady = window.__hf.buildReady || {{}};
      window.__hf.buildReady["ornament"] = setup({cfg});
    </script>
  </body>
</html>
"""


if __name__ == "__main__":
    for path, (w, h, label, k0, c0, k1, cy) in FORMATS.items():
        open(path, "w").write(page(w, h, label, k0, c0, k1, cy))
        print("wrote", path)
