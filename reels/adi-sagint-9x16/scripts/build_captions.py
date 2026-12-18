"""Write compositions/captions.html. Times come from when the original burned-in captions change,
split inside each original caption by the whisper word timings."""
import sys, os, html

PROJ = sys.argv[1]
GROUPS = [
    (0.15, 2.2, "Our partnership with SAGINT"),
    (2.2, 3.55, "is extremely important"),
    (3.55, 4.33, "for ADI,"),
    (4.4, 5.1, "because together"),
    (5.1, 5.85, "we can create"),
    (5.85, 7.6, "a product and technology"),
    (7.63, 10.4, "which does not exist today"),
    (10.4, 13.43, "on the big sovereign scale."),
    (14.23, 16.4, "SAGINT does the part related"),
    (16.4, 18.13, "to the physical world."),
    (18.53, 20.4, "It gives each and every lot"),
    (20.4, 21.8, "a digital identity"),
    (21.8, 22.73, "at the mine,"),
    (23.13, 24.2, "origin, shipment,"),
    (24.2, 26.0, "transformation, custodian,"),
    (26.13, 27.05, "and seals it"),
    (27.05, 28.63, "at every handover,"),
    (28.93, 30.9, "reconciles the mass,"),
    (30.9, 32.2, "so nothing disappears"),
    (32.2, 32.83, "in transit."),
    (33.27, 35.0, "And certifies that this lot"),
    (35.0, 35.8, "is eligible"),
    (35.8, 37.4, "before anything is minted"),
    (37.4, 38.4, "against it."),
    (39.1, 40.4, "It's already deployed on"),
    (40.4, 42.17, "gold, cobalt, lithium,"),
    (42.87, 44.0, "and it's the proof layer"),
    (44.0, 45.47, "behind the first American"),
    (45.5, 46.5, "critical minerals"),
    (46.5, 48.3, "traceability program."),
    (49.67, 51.25, "SAGINT takes no position"),
    (51.25, 52.07, "in trade."),
    (52.1, 53.95, "It's the independent"),
    (53.95, 54.97, "verifier,"),
    (55.0, 57.1, "and everything is happening"),
    (57.1, 58.3, "on ADI Chain."),
]

items = []
for i, (a, b, t) in enumerate(GROUPS):
    d = round(b - a, 3)
    items.append(
        f'    <div id="cap-{i}" class="cap clip" data-start="{a}" data-duration="{d}" data-track-index="0">'
        f'<span class="cap-text" id="cap-{i}-t">{html.escape(t)}</span></div>'
    )

doc = f"""<template>
  <style>
    #root {{ position: absolute; inset: 0; pointer-events: none; }}
    /* Bottom edge at y 1600: on the beard line of the full-bleed close-ups, clear of the username and the action rail. */
    .cap {{
      position: absolute; left: 0; width: 1080px; bottom: 320px;
      text-align: center; overflow: visible;
    }}
    .cap-text {{
      display: inline-block; white-space: nowrap;
      font-family: "Inter", sans-serif; font-weight: 700; font-size: 54px; line-height: 1.12;
      letter-spacing: -0.01em; color: #fff;
      text-shadow: 0 2px 14px rgba(0, 0, 0, 0.6), 0 0 3px rgba(0, 0, 0, 0.55);
    }}
  </style>
  <div id="root" data-composition-id="captions" data-width="1080" data-height="1920">
{chr(10).join(items)}
  </div>
  <script>
    const tl = gsap.timeline({{ paused: true }});
    const groups = {[[a, b] for a, b, _ in GROUPS]};
    groups.forEach(([a, b], i) => {{
      const el = document.getElementById(`cap-${{i}}-t`);
      tl.fromTo(el, {{ opacity: 0, y: 14 }}, {{ opacity: 1, y: 0, duration: 0.16, ease: "power2.out" }}, a);
      tl.to(el, {{ opacity: 0, duration: 0.1, ease: "power2.in" }}, b - 0.1);
    }});
    window.__timelines["captions"] = tl;
  </script>
</template>
"""
os.makedirs(os.path.join(PROJ, "compositions"), exist_ok=True)
open(os.path.join(PROJ, "compositions/captions.html"), "w").write(doc)
print("wrote", len(GROUPS), "caption groups")
