"""Writes the three root files from one template: index.html (16:9 master),
formats/vertical.html (9:16) and formats/portrait.html (4:5 still).

One continuous move: the camera starts wide on the tree and glides in and left,
past the red bauble, into the dark pocket of bokeh beside it. A soft light there
racks into focus as the ADI symbol, the wordmark wipes out from behind it, then
the greeting (compositions/greeting.html) lands on the music's final chord.

The 4K footage sits in a "world" box at its native 3840x2160; the camera is a
GSAP transform on that box (scale k, origin top-left). The logo lives in a second
box with the same transform, so it is locked to the scene while the camera moves.
Run from the project root:
    python3 formats/build.py && ./grade.sh
Edits made in Studio to index.html are overwritten by this script."""

LENGTH = 9.0
SRC_W, SRC_H = 3840, 2160
LOCKUP_AR = 678 / 231  # official ADI lockup SVG
SYMBOL_SHIFT = 39.4  # % of lockup width that centres the symbol alone (symbol centre 71.6 of 678)

# path: (width, height, label, start zoom, start centre, end zoom, end centre, logo top %, logo height %)
# Centres are in source pixels. Logo top/height match the greeting's layout tokens.
FORMATS = {
    "index.html": (1920, 1080, "16:9", 0.62, (2280, 1200), 1.0, (980, 560), 25.0, 13.0),
    "formats/vertical.html": (1080, 1920, "9:16", 0.92, (2350, 1100), 1.12, (700, 900), 33.5, 6.4),
    "formats/portrait.html": (1080, 1350, "4:5", 0.70, (2300, 1150), 0.95, (800, 760), 29.0, 8.0),
}


def cam(w, h, k, c):
    """GSAP x/y/scale that put source point c at the frame centre at zoom k."""
    ox, oy = c[0] - w / k / 2, c[1] - h / k / 2
    assert 0 <= ox and ox + w / k <= SRC_W and 0 <= oy and oy + h / k <= SRC_H, (w, h, k, c)
    return round(-ox * k, 2), round(-oy * k, 2), k, (ox, oy)


def page(w, h, label, k0, c0, k1, c1, logo_top, logo_h):
    x0, y0, _, _ = cam(w, h, k0, c0)
    x1, y1, _, (ox1, oy1) = cam(w, h, k1, c1)
    # Logo box in source pixels, placed so it lands exactly on its layout slot when the move ends.
    lh = logo_h / 100 * h / k1
    lw = lh * LOCKUP_AR
    lx = ox1 + (w / 2) / k1 - lw / 2
    ly = oy1 + (logo_top / 100 * h) / k1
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
      #wash {{ position: absolute; inset: 0; z-index: 2; background: radial-gradient(ellipse 90% 80% at 50% 45%, rgba(62, 0, 13, 0.36) 0%, rgba(43, 0, 9, 0.8) 100%); }}
      #lworld {{ z-index: 3; pointer-events: none; }}
      #lk {{ position: absolute; left: {lx:.1f}px; top: {ly:.1f}px; width: {lw:.1f}px; height: {lh:.1f}px; }}
      #lk img {{ position: absolute; inset: 0; width: 100%; height: 100%; display: block; }}
      #lk-symwrap {{ position: absolute; inset: 0; z-index: 2; }}
      /* The official lockup, unaltered: one copy shows the symbol, the other (a byte-identical copy) the wordmark. */
      #lk-sym {{ clip-path: inset(0 77.5% 0 0); filter: drop-shadow(0 0 {lh * 0.09:.1f}px rgba(255, 113, 10, 0.7)); }}
      #lk-word {{ clip-path: inset(0 0% 0 22.5%); }}
      #lk-glow {{ position: absolute; left: 10.6%; top: 50%; width: {lh * 3.2:.1f}px; height: {lh * 3.2:.1f}px; translate: -50% -50%;
        background: radial-gradient(circle, rgba(255, 140, 40, 0.5) 0%, rgba(255, 113, 10, 0.16) 30%, rgba(255, 113, 10, 0) 64%); }}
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
        <div id="lk" data-layout-allow-overflow>
          <div id="lk-symwrap">
            <div id="lk-glow"></div>
            <img id="lk-sym" src="assets/logo/adi-white-fullcolor.svg" alt="ADI symbol" />
          </div>
          <img id="lk-word" src="assets/logo/adi-white-fullcolor-b.svg" alt="ADI" />
        </div>
      </div>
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
      // The camera: wide on the tree, gliding in and left into the dark pocket beside it.
      tl.fromTo(".world", {{ x: {x0}, y: {y0}, scale: {k0} }}, {{ x: {x1}, y: {y1}, scale: {k1}, duration: 4.4, ease: "sine.inOut" }}, 0);

      // A soft light in the dark racks into focus as the ADI symbol while the tree falls soft.
      tl.fromTo("#lk-symwrap", {{ opacity: 0, scale: 1.25, filter: "blur({lh * 0.16:.1f}px)" }}, {{ opacity: 1, scale: 1, filter: "blur(0px)", duration: 1.35, ease: "power2.inOut" }}, 2.95);
      tl.to("#tree", {{ "--hf-color-grading-blur": 0.8, duration: 1.0, ease: "power2.inOut" }}, 3.6);
      tl.fromTo("#wash", {{ opacity: 0 }}, {{ opacity: 1, duration: 1.0, ease: "power2.inOut" }}, 3.7);

      // On the 4.30s beat the symbol slides into the lockup and the wordmark wipes out from behind it.
      tl.fromTo("#lk-symwrap", {{ xPercent: {SYMBOL_SHIFT} }}, {{ xPercent: 0, duration: 0.8, ease: "expo.out" }}, 4.3);
      tl.fromTo("#lk-word", {{ clipPath: "inset(0 100% 0 22.5%)", opacity: 0 }}, {{ clipPath: "inset(0 0% 0 22.5%)", opacity: 1, duration: 0.75, ease: "expo.out" }}, 4.47);
      tl.fromTo("#lk-glow", {{ opacity: 0.6 }}, {{ opacity: 1, duration: 1.2, ease: "power2.out" }}, 4.3);

      tl.set({{}}, {{}}, {LENGTH - 0.01});
      window.__timelines["main"] = tl;
    </script>
  </body>
</html>
"""


if __name__ == "__main__":
    for path, (w, h, label, k0, c0, k1, c1, lt, lh) in FORMATS.items():
        open(path, "w").write(page(w, h, label, k0, c0, k1, c1, lt, lh))
        print("wrote", path)
