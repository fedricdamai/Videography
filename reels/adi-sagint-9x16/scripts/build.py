"""Write index.html for the 9:16 reframe. Run: python3 -I build.py <project_dir>"""
import sys, os

PROJ = sys.argv[1]
SRC = "assets/source.mp4"
DUR = 61.1

# Crop layouts: (name, source x0, y0, w, h, scale, out left, out top, extra style)
TALK_H = 1503  # every talking shot ends here; the old captions sit below source y 885


def g(cid, x, y, w, h, s, left, top, m=56, rot=False, fade=None):
    """A graphic crop: content box (x, y, w, h) widened by m source px that fade to nothing."""
    if left is None:
        left = round((1080 - w * s) / 2)
    f = round(m * s)
    extra = f"feather:{f}" + (";rotate" if rot else "") + (f";fade:{fade}" if fade is not None else "")
    return (cid, x - m, y - m, w + 2 * m, h + 2 * m, s, left - f, top - f, extra)

LAYOUTS = {
    # close-up: 1.8x, window x 745-1345, y 110-885
    "cu": [("cu", 745, 50, 600, 835, 1.8, 0, 0, "")],
    # wide desk shot: 2.0x, window x 680-1220, y 0-697
    "wide": [("wide", 680, 0, 540, 752, 2.0, 0, 0, "")],
    # Graphic crops below are written as CONTENT boxes; g() widens each by a margin that fades out.
    # SAGINT: the physical world -> image card over its title
    "pw": [
        g("pw-card", 180, 260, 901, 599, 0.70, None, 292, fade=14.95),
        g("pw-text", 1150, 380, 480, 305, 0.92, 238, 752, fade=15.25),
    ],
    # Lot ID card over the four custody steps
    "lot": [
        g("lot-card", 222, 271, 558, 419, 0.86, None, 292, fade=19.05),
        # one crop per custody step, each faded in as the source reveals it
        g("lot-row1", 861, 290, 765, 92, 0.88, 203, 700, m=30, fade=19.55),
        g("lot-row2", 861, 391, 765, 92, 0.88, 203, 700 + round(101 * 0.88), m=30, fade=20.1),
        g("lot-row3", 861, 491, 765, 92, 0.88, 203, 700 + round(201 * 0.88), m=30, fade=20.7),
        g("lot-row4", 861, 592, 765, 92, 0.88, 203, 700 + round(302 * 0.88), m=30, fade=21.3),
    ],
    # Eligible -> Minted, stacked, arrow turned to point down
    "elig": [
        g("elig-card", 296, 321, 518, 377, 0.74, None, 290, fade=33.5),
        g("elig-arrow", 880, 494, 146, 32, 0.9, None, 652, m=10, rot=True, fade=34.45),
        g("elig-mint", 1104, 321, 520, 377, 0.74, None, 748, fade=34.95),
    ],
    # Already deployed on: Au Co Li
    "au": [
        g("au-label", 755, 234, 412, 30, 1.3, None, 440, m=30, fade=39.25),
        g("au-gold", 372, 332, 360, 417, 0.76, 93, 525, fade=39.35),
        g("au-cobalt", 782, 332, 358, 417, 0.76, 93 + round(410 * 0.76), 525, fade=39.55),
        g("au-lithium", 1190, 332, 358, 417, 0.76, 93 + round(818 * 0.76), 525, fade=39.85),
    ],
}

SEGMENTS = [  # (layout, start, end)
    ("cu", 0.0, 7.9),
    ("wide", 7.9, 14.8),
    ("pw", 14.8, 19.0),
    ("lot", 19.0, 26.2),
    ("cu", 26.2, 26.4),
    ("wide", 26.4, 33.4),
    ("elig", 33.4, 38.3),
    ("cu", 38.3, 39.1),
    ("au", 39.1, 42.9),
    ("cu", 42.9, 46.2),
    ("wide", 46.2, 50.0),
    ("cu", 50.0, 58.6),
]
GRAPHIC = {"pw", "lot", "elig", "au"}


def crop(cid, x0, y0, w, h, s, left, top, extra, start, end, z):
    ow, oh = round(w * s), round(h * s)
    if left is None:
        left = round((1080 - ow) / 2)
    cls = "crop"
    style = f"left:{left}px;top:{top}px;width:{ow}px;height:{oh}px;z-index:{z};"
    if "feather" in extra:
        cls += " feather"
        style += f"--f:{extra.split('feather:')[1].split(';')[0]}px;"
    wid = ""
    if "fade:" in extra:
        wid = f' id="{cid}-w"'
        style += "opacity:0;"
        FADES.append((f"{cid}-w", float(extra.split("fade:")[1].split(";")[0])))
    if "rotate" in extra:
        style += "transform:rotate(90deg);"
    vstyle = f"width:{round(1920*s)}px;height:{round(1080*s)}px;left:{-round(x0*s)}px;top:{-round(y0*s)}px;"
    d = round(end - start, 3)
    return (
        f'      <div{wid} class="{cls}" data-layout-allow-overflow style="{style}">\n'
        f'        <video id="{cid}" class="clip" src="{SRC}" muted playsinline\n'
        f'          data-start="{start}" data-duration="{d}" data-media-start="{start}" data-track-index="{TRACK[cid.split("-")[0]]}"\n'
        f'          style="{vstyle}"></video>\n'
        f"      </div>\n"
    )


FADES = []
TRACK = {"cu": 1, "wide": 1, "gbg": 2, "pw": 3, "lot": 3, "elig": 3, "au": 3, "end": 4}

body = []
count = {}
for lay, a, b in SEGMENTS:
    if lay in GRAPHIC:
        n = count["gbg"] = count.get("gbg", 0) + 1
        # moving background: the blurred speaker strip right of the cards, 4x
        body.append(crop(f"gbg-{n}", 1650, 250, 270, 480, 4.0, 0, 0, "", a, b, 1))
    for (cid, x0, y0, w, h, s, left, top, extra) in LAYOUTS[lay]:
        n = count[cid] = count.get(cid, 0) + 1
        body.append(crop(f"{cid}-{n}", x0, y0, w, h, s, left, top, extra, a, b, 2))

END_START = 58.6
end_video = crop("end-logo", 420, 330, 1080, 470, 1.0, 0, 420, "", END_START, DUR, 1)
end_video = end_video.replace('class="crop"', 'class="crop end-mask"')

fades = "\n".join(
    f'      tl.fromTo("#{i}", {{ opacity: 0 }}, {{ opacity: 1, duration: 0.22, ease: "power1.out" }}, {t});' for i, t in FADES
)

html = f"""<!doctype html>
<html lang="en">
  <head>
    <meta charset="UTF-8" />
    <meta name="viewport" content="width=1080, height=1920" />
    <script src="https://cdn.jsdelivr.net/npm/gsap@3.15.0/dist/gsap.min.js"></script>
    <style>
      :root {{
        --ground: #0b0c11;
        --end-ground: #04040c;
      }}
      * {{ margin: 0; padding: 0; box-sizing: border-box; }}
      html, body {{ width: 1080px; height: 1920px; overflow: hidden; background: var(--ground); }}
      #root {{ position: relative; width: 100%; height: 100%; overflow: hidden; background: var(--ground); }}
      /* A crop is a fixed window onto the 16:9 source; the video inside is scaled and offset. */
      .crop {{ position: absolute; overflow: hidden; }}
      .crop video {{ position: absolute; object-fit: fill; max-width: none; }}
      .feather {{
        -webkit-mask-image: linear-gradient(to right, transparent 0, #000 var(--f), #000 calc(100% - var(--f)), transparent 100%),
          linear-gradient(to bottom, transparent 0, #000 var(--f), #000 calc(100% - var(--f)), transparent 100%);
        -webkit-mask-composite: source-in;
        mask-image: linear-gradient(to right, transparent 0, #000 var(--f), #000 calc(100% - var(--f)), transparent 100%),
          linear-gradient(to bottom, transparent 0, #000 var(--f), #000 calc(100% - var(--f)), transparent 100%);
        mask-composite: intersect;
      }}
      #talk-area {{ position: absolute; left: 0; top: 0; width: 1080px; height: {TALK_H}px; overflow: hidden; }}
      /* Hides the edge where the talking-shot window stops, above the old burned-in captions. */
      #bottom-fade {{
        position: absolute; left: 0; top: 1280px; width: 1080px; height: 640px; z-index: 5; pointer-events: none;
        background: linear-gradient(to bottom, rgba(11,12,17,0) 0, rgba(11,12,17,0.5) 110px, rgba(11,12,17,0.9) 180px, var(--ground) 226px);
      }}
      #end {{ position: absolute; inset: 0; z-index: 6; }}
      #end-inner {{ position: absolute; inset: 0; background: var(--end-ground); opacity: 0; }}
      .end-mask {{
        -webkit-mask-image: radial-gradient(ellipse 50% 50% at 50% 50%, #000 55%, transparent 100%);
        mask-image: radial-gradient(ellipse 50% 50% at 50% 50%, #000 55%, transparent 100%);
      }}
    </style>
  </head>
  <body>
    <div id="root" data-composition-id="main" data-start="0" data-duration="{DUR}" data-width="1080" data-height="1920">
      <div id="talk-area">
{''.join(body)}      </div>
      <div id="bottom-fade"></div>
      <div id="end">
        <div id="end-inner">
{end_video}        </div>
      </div>
      <div id="captions" data-composition-id="captions" data-composition-src="compositions/captions.html"
        data-start="0" data-duration="{DUR}" data-track-index="6" data-track-kind="captions"
        data-width="1080" data-height="1920" style="position:absolute;inset:0;z-index:10;"></div>
      <audio id="vo" class="clip" src="assets/audio.m4a" data-start="0" data-duration="{DUR}" data-track-index="7"></audio>
    </div>
    <script>
      const tl = gsap.timeline({{ paused: true }});
{fades}
      tl.fromTo("#end-inner", {{ opacity: 0 }}, {{ opacity: 1, duration: 0.35, ease: "power1.inOut" }}, {END_START});
      window.__timelines["main"] = tl;
    </script>
  </body>
</html>
"""
open(os.path.join(PROJ, "index.html"), "w").write(html)
print("wrote index.html,", html.count("<video"), "video crops")
