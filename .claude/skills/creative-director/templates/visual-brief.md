# Visual brief: 3D, code-drawn film, motion spot

Fill this after the video blueprint, before any build. Evidence: `docs/code-3d-playbook.md`.

```
FORMAT: [motion / film / 3D scene / game / page], [length], [sizes: 16:9, 9:16, 4:5]
MODE: [offline: take as long as you need for each frame / real time: 60 fps on a laptop]
VIEWER: [who sees it, where, sound on or off]
ONE THING TO REMEMBER: [one sentence]
HERO OBJECT: [the one thing that gets half the remaining effort]
MUST APPEAR: [logo, product, exact copy, word for word]
MUST NOT APPEAR: [human faces up close, lighthouses, gradients, stock icons, extra text]
REFERENCES: [file or link, and what to take from each: spacing from this, color from that]
REALISM LIST: [eight things that make the real one look real]
DONE WHEN: [three checks anyone can do by looking]
```

Every adjective in it is a number. "Cinematic" is "low camera, one light source, slow push in".

## Stages, stop after each

1. Stills: one finished frame per shot, side by side.
2. Grey version: real proportions in meters, final camera, final timing, rough sound.
3. Light: one key, one weak fill, still grey.
4. Materials from the wear table, then the hero object.
5. Fresh critic on a contact sheet, before the long render.
6. Final render. Pull 12 frames, fix the two weakest.

## Fresh critic prompt

```
Start a subagent that has not seen this project. Give it only the brief and the contact sheet.
It reviews like a picky art director. Return a table: problem / where (time or place) / why it hurts / exact fix.
Five rows at most, worst first. No praise.
Always check: feet, wheels and objects touching the ground; hands through bodies;
props that vanish or move after a cut; eyes or colors that change between shots;
anything that looks like plastic, repeats too evenly or floats; flicker between back-to-back frames.
Fix all five, render again, put old and new side by side. Keep the new one only where it wins. Two rounds at most.
```

## Notes back, in three piles

```
Push: [what to take further]
Kill: [what to remove]
Leave alone: [what must not change]
```

Format for each note: place, problem, change, keep. "At 0:07 the box lands too softly. Cut the fall to 8 frames, add dust. Keep the camera."
