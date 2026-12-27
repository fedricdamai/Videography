# Design Bookmarks for Video

Source: an X post by [@stopslopai](https://x.com/stopslopai/status/2133116585770401822), shared 16 December 2026. 19 design links. The same list, sorted for UI work, lives in UIUXAgent at `knowledge/design-bookmarks.md`.

Seven of the 19 make or feed video. They're first. The rest help with stills, end cards and references.

## Safety check (16 December 2026)

Direct visits to these sites and to x.com are blocked from this session, so each one was checked through web search, its own indexed pages and third-party listings (Codrops, Awwwards, Product Hunt, Prori).

- 17 of 19 confirmed real and doing what the name says. Nothing parked, no crypto or gambling, no forced downloads found.
- 2 need care: `neaticons.com` and `toolcraft.sh`. See Cautions.
- Nothing is installed. Links only. Don't connect any site's MCP without the user's go-ahead.

## For video

| Site | What it does | Price | Where it fits in a film |
| --- | --- | --- | --- |
| [premotio.com](https://premotio.com) | Hundreds of motion presets for a poster or clip, exports looping video up to 4K. Awwwards SOTD | Unknown | Quick motion tests before building the shot in HyperFrames |
| [shotreel.app](https://shotreel.app) | Screenshots in, looping MP4 or WebM out. Runs in the browser, media stays local | 20 free templates at 720p, Pro up to 4K | Social cutdowns of product screens. For a hero UI shot, `/stageshow` still wins |
| [dotforge.vercel.app](https://dotforge.vercel.app) | Real-time dither animations: Bayer, halftone, blue noise, ASCII | Free | Dithered transitions and textures. Export as a plate and layer it |
| [ascii-magic.com](https://ascii-magic.com) | Turns images and video into color ASCII art, with animation export | Unknown | A terminal or retro beat. One shot, not a whole film |
| [profiles.gallery](https://profiles.gallery) | About 857 startups' launch videos, banners and logos, shown as they appear on X and LinkedIn | Free | Reference pull for launch films. Measure them with `tools/flow_report.py` |
| [vibrant.design](https://vibrant.design) | Curated sites, sections and launch videos | Free | Art direction and launch-film references |
| [inspicado.com](https://inspicado.com) | 465K real app screens, 118K flows, 24K creator ads | Free | Real UI flows to base a cursor walkthrough on, and creator-ad hooks to study |

## For stills and end cards

| Site | What it does | Price |
| --- | --- | --- |
| [ideogram.ai](https://ideogram.ai) | AI images with readable text inside | Freemium |
| [sceneries.ai](https://www.sceneries.ai) | Art-directed AI images, each with its prompt. No model training allowed | Unknown |
| [backgrounds.supply](https://backgrounds.supply) | 1,200+ gradient and AI backgrounds up to 6K, with prompts | Free and paid, from $29 |
| [whirrls.com](https://www.whirrls.com) | Hand-drawn decorative illustrations and emoji-style graphics | Paid pack |
| [neaticons.com](https://neaticons.com) | Neaticons: 1,200+ free, 23,000+ Pro icons in 7 styles | Free set, Pro $109 |
| [slidshift.com](https://slidshift.com) | About 1,180 designed slides; exports to PowerPoint, Keynote, PDF | 135 free, Pro $12/month |

## For UI and tooling

| Site | What it does | Price |
| --- | --- | --- |
| [refero.design](https://refero.design) | Searchable library of real app and web screens | Freemium |
| [affectui.com](https://www.affectui.com) | 312 React components and motion effects for AI products | 75 free (MIT), Pro from $249 |
| [dialkit.dev](https://dialkit.dev) | Live sliders and spring editors for tuning UI values. MIT, [github.com/joshpuckett/dialkit](https://github.com/joshpuckett/dialkit) | Free |
| [readymag.com](https://readymag.com) | No-code editorial site and presentation builder | Freemium |
| [designbookmark.com](https://designbookmark.com) | Directory of about 2,900 design tools in 59 categories | Free |
| [toolcraft.sh](https://toolcraft.sh) | Likely Toolcraft, an MIT starter kit for AI design apps | Free |

## Cautions

- **neaticons.com.** The Neaticons Gumroad store lists `neaticons.pro` as the official site. Download from there or Gumroad until `.com` is confirmed.
- **toolcraft.sh.** Search never tied this domain to the Toolcraft project. Open it once before relying on it.
- **dotforge.vercel.app.** A free Vercel subdomain. It can vanish or change hands. Save the exported plates, not the link.
- **AI images in a client film.** Check each site's license before a paid render. Never use one to fake a real person's likeness (see CLAUDE.md).
- **Preset motion.** A preset from premotio or Shotreel is a sketch, not a shot. One film keeps one style, per `/creative-director`.

## See also

- `docs/code-3d-playbook.md`: 16 GitHub repos for 3D, physics, VFX and tracking, from a 26 December 2026 X post, each checked the same way. Links only.
