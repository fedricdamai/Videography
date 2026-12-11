"""Writes the three root files from one template: index.html (16:9 master),
formats/vertical.html (9:16) and formats/portrait.html (4:5 still).
Each mounts the same footage, music and greeting overlay; only the canvas and
the horizontal crop point of each shot change. Run from the project root:
    python3 formats/build.py
then apply the grade with ./grade.sh (it writes data-color-grading via the CLI).
Edits made in Studio to index.html are overwritten by this script: change the
SHOTS table here instead."""

# id, file, start, duration, push (end scale), crop x% for 9:16, crop x% for 4:5
SHOTS = [
    ("s1", "s1-garland.mp4", 0.00, 1.51, 1.05, 62, 58),
    ("s2", "s2-ornament.mp4", 1.51, 1.60, 1.05, 42, 45),
    ("s3", "s3-toast.mp4", 3.11, 1.11, 1.04, 46, 48),
    ("s4", "s4-fireside.mp4", 4.22, 1.07, 1.04, 30, 35),
    ("s5", "s5-tree.mp4", 5.29, 6.71, 1.10, 50, 50),
]
FORMATS = {
    "index.html": (1920, 1080, None, "16:9"),
    "formats/vertical.html": (1080, 1920, 5, "9:16"),
    "formats/portrait.html": (1080, 1350, 6, "4:5"),
}


def page(w, h, crop_col, label):
    cams, pushes = [], []
    for k, (sid, f, start, dur, push, x916, x45) in enumerate(SHOTS):
        x = 50 if crop_col is None else (x916 if crop_col == 5 else x45)
        style = f"object-position: {x}% 50%" + ("; --hf-color-grading-blur: 0" if sid == "s5" else "")
        cams.append(
            f'      <div class="cam" id="cam-{sid}" style="z-index: {k + 1}">\n'
            f'        <video id="{sid}" class="clip" src="assets/footage/{f}" data-start="{start}" '
            f'data-duration="{dur}" data-track-index="0" muted playsinline style="{style}"></video>\n'
            f"      </div>"
        )
        pushes.append(
            f'      tl.fromTo("#cam-{sid}", {{ scale: 1 }}, {{ scale: {push}, duration: {dur}, '
            f'ease: "{"power2.out" if sid == "s5" else "none"}" }}, {start});'
        )
    cams_html = "\n".join(cams)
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
      .cam {{ position: absolute; inset: 0; overflow: hidden; }}
      .cam video {{ position: absolute; left: 0; top: 0; width: 100%; height: 100%; object-fit: cover; }}
      #greeting {{ z-index: 20; }}
    </style>
  </head>
  <body>
    <div id="root" data-composition-id="main" data-start="0" data-duration="12" data-width="{w}" data-height="{h}">
{cams_html}
      <div
        id="greeting"
        data-composition-id="greeting"
        data-composition-src="compositions/greeting.html"
        data-start="0"
        data-duration="12"
        data-track-index="1"
        data-track-kind="graphics"
        data-width="{w}"
        data-height="{h}"
      ></div>
      <audio id="music" class="clip" src="assets/audio/music.m4a" data-start="0" data-duration="12" data-track-index="2" data-volume="1"></audio>
    </div>
    <script>
      window.__timelines = window.__timelines || {{}};
      const tl = gsap.timeline({{ paused: true }});
      // A slow camera drift inside every shot; the last one keeps pushing under the greeting.
{chr(10).join(pushes)}
      // The tree defocuses into bokeh as the burgundy wash comes in (blur is the footage treatment's own).
      tl.to("#s5", {{ "--hf-color-grading-blur": 0.8, duration: 1.0, ease: "power2.inOut" }}, 5.8);
      tl.set({{}}, {{}}, 11.99);
      window.__timelines["main"] = tl;
    </script>
  </body>
</html>
"""


if __name__ == "__main__":
    for path, (w, h, col, label) in FORMATS.items():
        open(path, "w").write(page(w, h, col, label))
        print("wrote", path)
