# Chimera Wallet: slice reveal

24 s, 1080x1080, 60 fps. A navy jelly tile sits on a wood table. One knife halves the grid on
every pass (1 cell, then 2, 4 ... 16,384). It stops on each line, presses down through the jelly,
holds, lifts and glides on; between directions it pivots in a diagonal arc. From 8 lines up it
presses once and drags through. Each new cell takes the colour of the logo under it,
so the lockup resolves out of the pixels. Two last passes melt the mosaic into the crisp logo,
the corners round off, and a highlight slides across the gloss.

Format borrowed from the "satisfying knife slice" logo reveals; everything here is built fresh in
Three.js with Chimera's own mark, navy and green.

## Files

| File | What it holds |
| --- | --- |
| `index.html` | Root composition: the WebGL canvas, the SFX track, brand colour variables |
| `assets/render.js` | The 3D scene: tile, cells, knife, table, lighting, the reveal logic |
| `assets/timing.js` | The knife's track (swing, press, hold, lift, drag) and every cut time. Picture and sound both read it |
| `assets/logo/chimera-mark.svg` | The mark, from chimerawallet.com/favicon.svg |
| `assets/logo/chimera-wordmark.svg` | CHIMERA, traced from the supplied lockup PNG |
| `assets/fonts/` | Titillium Web (the site's face), used for WALLET |
| `sound/cues.mjs`, `sound/mix.py` | Cut times from `timing.js`, mixed into `assets/audio/slice-sfx.wav` |

## Brand values

- Tile `#151326` (Chimera navy, from the site CSS)
- Mark and CHIMERA `#ffffff`
- WALLET `#1dff78` (sampled from the supplied logo)
- Glow and knife rings `#00fc6a` (site `--brand-green`)

All four are composition variables, so they can be changed in the HyperFrames Studio Variables panel.

## Rebuild the sound

Audio files are git-ignored. To regenerate the SFX track, fetch the clips into `.media/audio/sfx/`
with `npx hyperframes media-use resolve --type sfx` ("knife slice cut", "knife chop cutting board",
"knife swish"), copy `whoosh-short.mp3` and `impact-bass-2.mp3` from the media-use bundled library,
then:

```bash
node sound/cues.mjs && python3 sound/mix.py
```

Credit: "knife_chop.wav" by deleted_user_877451, CC BY 3.0,
https://freesound.org/people/deleted_user_877451/sounds/66113. Include it wherever the video is published.

## Render

```bash
npx hyperframes lint && npx hyperframes check
npx hyperframes render --fps 60 --quality delivery --output renders/chimera-slice-v2.mp4
```
