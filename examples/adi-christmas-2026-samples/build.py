"""Writes one 4:5 root file per scene: index.html (fireplace) and variants/*.html.

The look follows the client's reference posts (Eid lanterns, Ramadan city, ADI ornament):
one festive scene held almost still with a slow pull-back, the small ADI lockup top
centre, then a two-word headline under it, first word Electric Orange, second word
Pearl White, letters landing left to right with a warm glow.

Run from this folder:  python3 build.py && ./grade.sh
Edits made in Studio to these files are overwritten by this script."""

LENGTH = 8.0
W, H = 1080, 1350

# name: (footage, video height px, source x that sits at frame centre (0..1), video top px,
#        fill colours above the video (top, bottom), top shade strength, camera origin y %)
SCENES = {
    "fireplace": ("fireplace", 1350, 0.37, 0, None, 0.92, 62),
    "trees": ("trees", 1110, 0.50, 260, ("#020b2c", "#006bb1"), 0.35, 55),
    "moon": ("moon", 1350, 0.64, 0, None, 0.55, 55),
    "star": ("star", 1180, 0.50, 230, ("#050b1f", "#182857"), 0.40, 55),
}

HEAD = [("MERRY", "orange"), ("CHRISTMAS", "white")]


def letters():
    out = []
    for i, (word, tone) in enumerate(HEAD):
        if i:
            out.append('<span class="gap"> </span>')
        out.append(f'<span class="word {tone}">' + "".join(f'<span class="ch">{c}</span>' for c in word) + "</span>")
    return "".join(out)


def page(name, footage, vh, fx, top, fill, shade, oy):
    vw = vh * 16 / 9
    left = W / 2 - fx * vw
    assert left <= 0 and left + vw >= W, (name, left)
    assert top + vh >= H, (name, "video must reach the bottom edge")
    fill_css = f"linear-gradient(to bottom, {fill[0]} 0%, {fill[1]} 100%)" if fill else "#000"
    fill_h = top + vh * 0.18 if fill else 0
    mask = "mask-image: linear-gradient(to bottom, transparent 0%, #000 18%);" if fill else ""
    return f"""<!doctype html>
<html lang="en">
  <head>
    <meta charset="UTF-8" />
    <meta name="viewport" content="width={W}, height={H}" />
    <title>ADI: Merry Christmas ({name})</title>
    <script src="https://cdn.jsdelivr.net/npm/gsap@3.15.0/dist/gsap.min.js"></script>
    <style>
      @font-face {{ font-family: "Staff XXX Condensed"; src: url("assets/fonts/StaffXXXCondensed-Bold.otf") format("opentype"); font-weight: 700; }}
      * {{ margin: 0; padding: 0; box-sizing: border-box; }}
      html, body {{ width: {W}px; height: {H}px; overflow: hidden; background: #000; }}
      #root {{ position: relative; width: 100%; height: 100%; overflow: hidden; }}
      /* The camera: a slow pull-back on the whole scene. */
      #cam {{ position: absolute; inset: 0; transform-origin: 50% {oy}%; }}
      #fill {{ position: absolute; left: 0; top: 0; width: 100%; height: {fill_h:.0f}px; background: {fill_css}; }}
      #scene {{ position: absolute; left: {left:.1f}px; top: {top}px; width: {vw:.1f}px; height: {vh}px; object-fit: cover; {mask} }}
      /* Night sky weight behind the type, as in the references. */
      #shade {{ position: absolute; inset: 0; z-index: 2; background: linear-gradient(to bottom, rgba(3, 8, 28, {shade}) 0%, rgba(3, 8, 28, {shade * 0.6:.2f}) 26%, rgba(3, 8, 28, 0) 44%); }}
      #lockup {{ position: absolute; z-index: 5; left: {W / 2 - 84}px; top: 60px; width: 168px; height: 57.2px; }}
      #flare {{ position: absolute; z-index: 6; left: 0; top: 0; width: 120px; height: 120px; margin: -60px 0 0 -60px; border-radius: 50%;
        background: radial-gradient(circle, rgba(255, 255, 255, 0.95) 0%, rgba(255, 196, 120, 0.55) 28%, rgba(255, 113, 10, 0) 70%); mix-blend-mode: screen; }}
      #head {{ position: absolute; z-index: 5; left: 0; right: 0; top: 190px; text-align: center; white-space: nowrap;
        font-family: "Staff XXX Condensed", sans-serif; font-weight: 700; font-size: 166px; line-height: 1; letter-spacing: 0.005em; }}
      #head .ch {{ display: inline-block; text-shadow: 0px 4px 14px rgba(0, 0, 0, 0.45); }}
      #head .orange {{ color: #ff710a; }}
      #head .white {{ color: #fffdfa; }}
      #head .gap {{ display: inline-block; width: 0.22em; }}
    </style>
  </head>
  <body>
    <div id="root" data-composition-id="main" data-start="0" data-duration="{LENGTH}" data-width="{W}" data-height="{H}">
      <div id="cam" data-layout-ignore>
        <div id="fill"></div>
        <video id="scene" class="clip" src="assets/footage/{footage}.mp4" data-start="0" data-duration="{LENGTH}" data-track-index="0" muted playsinline></video>
      </div>
      <div id="shade" data-layout-ignore></div>
      <img id="lockup" class="clip" src="assets/logo/adi-white-fullcolor.svg" alt="ADI" data-start="0" data-duration="{LENGTH}" data-track-index="1" />
      <div id="flare" class="clip" data-start="0" data-duration="{LENGTH}" data-track-index="2" data-layout-ignore></div>
      <div id="head" class="clip" data-start="0" data-duration="{LENGTH}" data-track-index="3">{letters()}</div>
      <audio id="music" src="assets/audio/music.m4a" data-start="0" data-duration="{LENGTH}" data-track-index="4"></audio>
    </div>
    <script>
      window.__timelines = window.__timelines || {{}};
      const tl = gsap.timeline({{ paused: true }});
      // Pull back slowly, then keep drifting.
      tl.fromTo("#cam", {{ scale: 1.14 }}, {{ scale: 1.0, duration: {LENGTH}, ease: "power2.out" }}, 0);
      // The lockup: a spark finds the symbol, then sweeps across the wordmark.
      const L = {W / 2 - 84}, LY = 88.6;
      tl.fromTo("#flare", {{ x: L + 22, y: LY, scale: 0.2, opacity: 0 }}, {{ scale: 1.15, opacity: 1, duration: 0.35, ease: "power2.out" }}, 0.9);
      tl.fromTo("#lockup", {{ clipPath: "inset(0% 100% 0% 0%)" }}, {{ clipPath: "inset(0% 0% 0% 0%)", duration: 0.75, ease: "power2.inOut" }}, 1.05);
      tl.to("#flare", {{ x: L + 168, duration: 0.75, ease: "power2.inOut" }}, 1.05);
      tl.to("#flare", {{ opacity: 0, scale: 0.4, duration: 0.35, ease: "power1.in" }}, 1.75);
      // The headline lands left to right: each letter slides in blurred and glowing, then settles.
      tl.fromTo("#head .ch",
        {{ opacity: 0, x: -36, filter: "blur(14px)", textShadow: "0px 0px 34px rgba(255,190,110,0.95)" }},
        {{ opacity: 1, x: 0, filter: "blur(0px)", textShadow: "0px 4px 14px rgba(0,0,0,0.45)", duration: 0.55, ease: "power3.out", stagger: 0.05 }},
        1.95);
      tl.set({{}}, {{}}, {LENGTH - 0.01});
      window.__timelines["main"] = tl;
    </script>
  </body>
</html>
"""


if __name__ == "__main__":
    for i, (name, cfg) in enumerate(SCENES.items()):
        path = "index.html" if i == 0 else f"variants/{name}.html"
        open(path, "w").write(page(name, *cfg))
        print("wrote", path)
