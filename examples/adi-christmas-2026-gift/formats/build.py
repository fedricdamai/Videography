"""Writes the three root files: index.html (16:9), formats/vertical.html (9:16), formats/portrait.html (4:5).

One real, top-down shot of a Christmas table. Hands set a wrapped present down, then stick a
note on it. The note reads MERRY CHRISTMAS! - ADI in pencil, with the ADI symbol sketched
beside the name (composited by tools/tag_plate.py). Once the note is down, the camera leans in
until it can be read. Nothing else is added.

The 4K plate sits in a "world" box at native size; the camera is a GSAP tween on that box.
Run from the project folder:  python3 formats/build.py && ./grade.sh
Edits made in Studio to these files are overwritten by this script."""

LENGTH = 11.0
SRC_W, SRC_H = 3840, 2160
PUSH = (5.6, 9.6)  # the lean-in starts once the hand has let go of the note

# path: (width, height, label, start zoom, start centre, end zoom, end centre)  centres in source px
FORMATS = {
    "index.html": (1920, 1080, "16:9", 0.5, (1920, 1080), 1.1, (2966, 1180)),
    "formats/vertical.html": (1080, 1920, "9:16", 0.889, (3100, 1080), 1.25, (3040, 1215)),
    "formats/portrait.html": (1080, 1350, "4:5", 0.625, (2950, 1080), 1.1, (3030, 1200)),
}


def check(w, h, k0, c0, k1, c1, label):
    """The camera must never show past the footage's edge, at any point of the push.
    The centre and the zoom move together (the zoom pivots on the centre), so the view is
    centre +- size/(2 zoom) all the way."""
    for s in range(101):
        p = s / 100
        k = k0 + (k1 - k0) * p
        cx, cy = c0[0] + (c1[0] - c0[0]) * p, c0[1] + (c1[1] - c0[1]) * p
        assert cx - w / (2 * k) >= -0.01 and cy - h / (2 * k) >= -0.01, (label, p)
        assert cx + w / (2 * k) <= SRC_W + 0.01 and cy + h / (2 * k) <= SRC_H + 0.01, (label, p)


def page(w, h, label, k0, c0, k1, c1):
    check(w, h, k0, c0, k1, c1, label)
    return f"""<!doctype html>
<html lang="en">
  <head>
    <meta charset="UTF-8" />
    <meta name="viewport" content="width={w}, height={h}" />
    <title>ADI: Merry Christmas 2026 ({label})</title>
    <script src="https://cdn.jsdelivr.net/npm/gsap@3.15.0/dist/gsap.min.js"></script>
    <style>
      * {{ margin: 0; padding: 0; box-sizing: border-box; }}
      html, body {{ width: {w}px; height: {h}px; overflow: hidden; background: #ece8ef; }}
      #root {{ position: relative; width: 100%; height: 100%; overflow: hidden; }}
      #world {{ position: absolute; left: 0; top: 0; width: {SRC_W}px; height: {SRC_H}px; transform-origin: 0 0; }}
      #gift {{ position: absolute; inset: 0; width: 100%; height: 100%; object-fit: cover; }}
    </style>
  </head>
  <body>
    <div id="root" data-composition-id="main" data-start="0" data-duration="{LENGTH}" data-width="{w}" data-height="{h}">
      <div id="world" data-layout-ignore>
        <video id="gift" class="clip" src="assets/footage/gift.mp4" data-start="0" data-duration="{LENGTH}" data-track-index="0" muted playsinline></video>
      </div>
      <audio id="music" src="assets/audio/music.m4a" data-start="0" data-duration="{LENGTH}" data-track-index="1"></audio>
    </div>
    <script>
      window.__timelines = window.__timelines || {{}};
      const tl = gsap.timeline({{ paused: true }});
      // A slow lean-in on the note once it is down, as if someone stepped closer to read it.
      // One camera value (centre and zoom) is tweened and the transform is set from it each frame,
      // so the zoom always pivots on the centre and the view never leaves the footage.
      const cam = {{ cx: {c0[0]}, cy: {c0[1]}, k: {k0} }};
      const place = () => gsap.set("#world", {{ x: {w / 2} - cam.k * cam.cx, y: {h / 2} - cam.k * cam.cy, scale: cam.k, transformOrigin: "0px 0px" }});
      place();
      tl.to(cam, {{ cx: {c1[0]}, cy: {c1[1]}, k: {k1}, duration: {PUSH[1] - PUSH[0]}, ease: "power2.inOut", onUpdate: place }}, {PUSH[0]});
      tl.set({{}}, {{}}, {LENGTH - 0.01});
      window.__timelines["main"] = tl;
    </script>
  </body>
</html>
"""


if __name__ == "__main__":
    for path, cfg in FORMATS.items():
        open(path, "w").write(page(*cfg))
        print("wrote", path)
