"""Writes the three root files from one template: index.html (16:9 master),
formats/vertical.html (9:16) and formats/portrait.html (4:5 still).
All three mount the same single shot, music and greeting overlay; only the canvas
and the crop point change. Run from the project root:
    python3 formats/build.py && ./grade.sh
Edits made in Studio to index.html are overwritten by this script."""

LENGTH = 9.0
FORMATS = {
    # path: (width, height, crop x%, label)
    "index.html": (1920, 1080, 50, "16:9"),
    "formats/vertical.html": (1080, 1920, 44, "9:16"),
    "formats/portrait.html": (1080, 1350, 46, "4:5"),
}


def page(w, h, x, label):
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
      #cam {{ position: absolute; inset: 0; overflow: hidden; }}
      #cam video {{ position: absolute; left: 0; top: 0; width: 100%; height: 100%; object-fit: cover; }}
      #greeting {{ z-index: 20; }}
    </style>
  </head>
  <body>
    <div id="root" data-composition-id="main" data-start="0" data-duration="{LENGTH}" data-width="{w}" data-height="{h}">
      <div id="cam">
        <video id="tree" class="clip" src="assets/footage/tree.mp4" data-start="0" data-duration="{LENGTH}" data-track-index="0" muted playsinline style="object-position: {x}% 50%; --hf-color-grading-blur: 0"></video>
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
      // One continuous take: the camera creeps toward the tree the whole way through.
      tl.fromTo("#cam", {{ scale: 1 }}, {{ scale: 1.12, duration: {LENGTH}, ease: "power1.out" }}, 0);
      // On the beat at 3.99s the lights soften into bokeh (blur is the footage treatment's own).
      tl.to("#tree", {{ "--hf-color-grading-blur": 0.8, duration: 1.0, ease: "power2.inOut" }}, 3.9);
      tl.set({{}}, {{}}, {LENGTH - 0.01});
      window.__timelines["main"] = tl;
    </script>
  </body>
</html>
"""


if __name__ == "__main__":
    for path, (w, h, x, label) in FORMATS.items():
        open(path, "w").write(page(w, h, x, label))
        print("wrote", path)
