# Code-Drawn 3D and Film Playbook

Opus 5.6 doesn't generate video. It writes a program, and the program draws every frame. That one fact is why a wrong logo in second four is a one-line fix instead of a reroll.

Learned 27 December 2026 from three X posts. Read with `.claude/skills/hyperframes/references/types/3d.md` (the build rules) and `.claude/skills/creative-director/templates/visual-brief.md` (the brief).

## Sources

| Post | What it is | What we took |
| --- | --- | --- |
| [@alexandr_wang](https://x.com/alexandr_wang/status/2136982551881527329), 27 Dec | Quotes [@Monisburst](https://x.com/Monisburst/status/2136502194124034100): a 34s 4K spec film, "how I would present Muse if Meta hired me". 502K views, 2.4K likes. Wang replied "when can you interview?" | A spec film for the company you want to work for is a portfolio piece that travels. Measured below |
| [@0xrivvian](https://x.com/0xrivvian/status/2136786739062587523), 26 Dec | A 35s 4:5 reel listing 16 GitHub repos for 3D video with Claude Code. Quotes [@0xclayo](https://x.com/0xclayo/status/2136454503201161695)'s article "The Opus 5.6 Production Handbook" | The repo list (safety-checked below), the reel's format, and the handbook's tables, render contract and repair table |
| [@cryptowluha](https://x.com/cryptowluha/status/2135348319060631932), 22 Dec | Article "Opus 5.6 Playbook: Turn Claude Into Your Motion Design, 3D and Game Studio". A couple hundred posts distilled, plus the author's own 37s code-only cartoon | Stills first, grey version first, the hero-object rule, the fresh-critic pass, what broke and when to catch it |

Embedded posts we also read: [Alex Albert's quality snippet](https://x.com/alexalbert__/status/2135109365401309225), [Theo's weak-spot list](https://x.com/theo/status/2135116259197145310), [the alpine three-model test](https://x.com/ridark_eth/status/2135116628467810666).

The posts' videos were downloaded once for measurement and are not in git.

## The two references, measured

`tools/flow_report.py` on the downloaded files:

| | Muse spec film (16:9) | 16-repos reel (4:5) |
| --- | --- | --- |
| Length | 34.4s | 34.9s |
| Hard cuts | 8 | 32 |
| Median shot | 3.37s | 0.88s (2 beats) |
| Tempo, sync | 123 BPM, cuts follow action | 136 BPM, locked to the beat |
| Loudness | -25.5 LUFS (too quiet for a feed) | -14.1 LUFS |
| Cuts per second by third | 0.09 / 0.52 / 0.09 | 0.86 / 1.2 / 0.69 |

**Muse: few cuts, many changes.** Only 8 hard cuts in 34 seconds, yet nothing sits still. "Introducing" types on, the M logo draws itself, a chat chip becomes a node graph, a cursor drags "Browse the web" into "Work across all apps", app icons orbit a person. One object keeps turning into the next. A morph is a transition the cut counter can't see, so a slow median shot is fine here. Judge a morph film by its transitions, not its cuts.

Its world: pale lavender, a dotted grid, one blue, one clay mascot, live-action stock with white UI chips laid on top. The last third fades to "You stay in control" in code brackets and the logo.

It also has three typos on screen ("Domorethen", "more then", "limet"). 500K people watched them. Spell-check every frame.

**16 repos: one card, sixteen times.** Every card has the same frame: category top left, "n/16" top right, the repo name in heavy caps bottom left, one plain line under it ("puts bones in any 3D character"), stars bottom right. Only the picture changes, so the eye learns where to look by card three. The hook splits the frame: half finished render, half wireframe or code, with "THIS BIRD is code". It ends on a curved wall of every clip and "16 GITHUB REPOS, link in the post".

## What code draws well, and what it doesn't

Draws well: light, water, weather, space, objects, buildings, toys, silhouettes, type, UI.

Draws badly, and what to do:

| Weak spot | Do this |
| --- | --- |
| Human faces | Keep people small, far away or turned away. Or use toys and objects. Two tin eyelids and a head tilt carry more feeling than a cursed face |
| Headlines and jokes | We write them. Put `[COPY NEEDED]` where text is missing |
| Lighthouses nobody asked for | Put them in MUST NOT APPEAR |
| Taste in a glossy brand film with no direction | Direct it. References plus a picky-audience line |

## Work order

1. **Brief.** Fill `templates/visual-brief.md`. Every adjective becomes a number (table below). Say the mode: offline ("take as long as you need for each frame") or real time ("60 fps on a laptop"). The two lead to very different code.
2. **Stills.** One finished frame per shot, side by side. Redo the weakest before anything moves. It saves more time than any other step.
3. **Grey version.** Grey boxes, real proportions in meters, final camera path, rough sound. If it's boring in grey, snow and bloom won't save it.
4. **Light.** One main source, one weak fill. Still grey.
5. **Materials,** from the wear table below.
6. **Hero object.** Half of the remaining effort goes into one object (the train, the stall, the robot).
7. **Fresh critic before the long render.** A subagent that didn't build it gets the brief and a contact sheet. Its list: feet or wheels that float, hands through bodies, props that vanish after a cut, eyes or colors that change between shots, anything plastic. Fix that list, then render. The cartoon author ran this check after the long render and redid 15 of 38 pieces.
8. **Final render,** then pull 12 frames and fix the two weakest. "Make visuals look better" once, near the end: Anthropic's docs say it improves most visuals, at 15 to 40% more output tokens.

Drafts at half size and 30 fps (one eighth of the pixels of the final). Full quality only at the end.

## Realism

Before building, write down eight things that make the real one look real: snow packed between the rails, dirty windows, lamp light inside the smoke. Then crop three to five random spots at 200%. Anything that looks plastic, repeats too evenly or floats gets redone.

Wear by material:

| Material | Ask for |
| --- | --- |
| Metal | Uneven roughness, brighter worn edges |
| Glass | Dust, fingerprints, a slight tint |
| Wood | Grain that follows the shape, darker ends |
| Concrete | Stains under ledges, small chips |
| Fabric | Soft folds, loose fibers at the edges |
| Snow | Blue shadows, soft edges on everything it covers |

## Adjectives into numbers

| Instead of | Write |
| --- | --- |
| Modern and clean | Two colors, one font, half the frame empty |
| Dynamic | Each move 15 frames, no pause longer than 10 |
| Cinematic | Low camera, one light source, slow push in |
| Realistic | Dust on the glass, scratched edges, uneven paint |
| Epic | The object fills 10% of the first shot and 80% of the last |
| Playful | Overshoot 10%, settle in two bounces |
| Premium | One object, dark background, one highlight moving across it |

Motion timing at 60 fps: icon or small text 12 to 18 frames, card 20 to 30, large object 35 to 50, logo settle 45 to 60, gap inside a group 3 to 5, any line of text holds at least 60.

## Story without faces

Plan a short film as a table before a single frame: shot, on screen, camera, seconds. Five shots, about 40 seconds, one change per shot. If you can remove a row and still follow the story, remove it. Every camera move needs a reason; if you can't name it, lock the camera. The lead object is built once and reused, so it can't drift between shots.

A real object can do the animating. Film a ball bouncing on your phone, track it frame by frame, give that curve to one letter. Real things move better than anything you can describe.

## Many agents

For a big world, split it: one agent, one narrow job (trees only, water only, sound only). Build the tester first, something that moves through the world and logs where it gets stuck, what flickers and what loads slowly. Builders fix that list and nothing else. Two agents at the end get one mission: make it faster. Anthropic's Manhattan build used 100+ agents this way; four is enough for a street.

## The quality line

Alex Albert pastes a paragraph like this into prompts for 3D games and videos (paraphrased; the original is linked above):

> Make it good enough that someone who does this for a living would be impressed. Take your time and make the creative calls yourself. Study references of the real thing, get a rough version working end to end, then spend most of the time looking at what you made: render it, zoom in, compare to the references, check back-to-back frames for flicker. Fix whatever looks worst, then look again. When you think you're done, that's the first draft: have a fresh subagent critique the frames like a picky expert, then take another full pass. Tell me what's still weak or what you couldn't check.

For unattended runs add: work only in this folder; don't publish, send, buy or delete outside it; always keep a version that plays; nothing new in the last hour, only the final render and checks; leave a note on what to watch first and what's still weak.

## Cost, as reported

| What | Time | Bill |
| --- | --- | --- |
| Alpine train, 3D scene, one shot | 10m 32s | $3.17 |
| Pixel-art flight simulator | 25 min | $7.85 |
| Falcon hunting a rabbit, first person | 44 min | $13 |
| 37s code-only cartoon, path traced, 900 frames, ~2,800 lines | 12 hours, much of it rendering | Not shared |

Single posts, not a price list. Three of them land near 30 cents a minute. Start on medium effort; go up only after a small test shows the difference.

## Repos from the 16-repos reel

Star counts are the post's claims. Aggregator sites disagree on several of them. **Nothing here is installed.** Check the repo, its license and its install script before adding any of it, and ask the user first.

| Repo | Does | Status (checked 27 Dec 2026 via search) | Fit for us |
| --- | --- | --- | --- |
| [EL4CTEO/blender-skills](https://github.com/EL4CTEO/blender-skills) | Claude Code skills that drive Blender headless: build, animate, render, verify | Real, MIT. Post says 7.5K stars, aggregators say 1K to 5.6K | When a shot needs Blender-grade 3D; render to a plate, composite in HyperFrames |
| [ntsc-rs/ntsc-rs](https://github.com/ntsc-rs/ntsc-rs) | VHS and analog TV look | Well known | One retro beat, as a grade on a plate |
| [dgreenheck/ez-tree](https://github.com/dgreenheck/ez-tree) | Procedural 3D trees in Three.js | Well known | Trees in a Three.js scene; seed every tree |
| [VAST-AI-Research/UniRig](https://github.com/VAST-AI-Research/UniRig) | Auto-rigs a 3D character (SIGGRAPH 2025) | Real. Some checkpoints still pending; successor is SkinTokens | Rigging a mascot. Needs a GPU |
| [facebookresearch/sam-3d-objects](https://github.com/facebookresearch/sam-3d-objects) | One photo in, posed 3D object out (Gaussian splats) | Real, SAM License, gated weights, NVIDIA GPU with 32 GB | Turning a product photo into a 3D hero object. Not on this container |
| [TiElixir/blender-anything](https://github.com/TiElixir/blender-anything) | Phone video of a place in, Blender scene out at real scale | Real but small: post says 2.4K stars, aggregator says 56, security scan pending | Wait until it's vetted |
| [KlingAIResearch/LivePortrait](https://github.com/KlingAIResearch/LivePortrait) | Makes a photo smile and talk | Well known | Never on a real person without written permission (CLAUDE.md). Fine for an original mascot |
| [CesiumGS/cesium](https://github.com/CesiumGS/cesium) | The real Earth in 3D in the browser | Well known | Map fly-ins; check data licenses |
| [jrouwe/JoltPhysics](https://github.com/jrouwe/JoltPhysics) | Game physics | Well known | Simulate once at load, look up by time (3d.md) |
| [AcademySoftwareFoundation/openvdb](https://github.com/AcademySoftwareFoundation/openvdb) | Film smoke, fire and clouds | Well known | Through Blender, as plates |
| [google-ai-edge/mediapipe](https://github.com/google-ai-edge/mediapipe) | Hand, face and body tracking | Well known | Tracking a real hand to drive type or UI |
| [gokayfem/shader-skills](https://github.com/gokayfem/shader-skills) | Agent skill for GLSL shaders | Real, scanned A by one directory | Light, clouds, backgrounds as shaders |
| [alchaincyf/huashu-art-motion](https://github.com/alchaincyf/huashu-art-motion) | 35 art styles that move, as guidance cards | Real, MIT; reviewers say cards, not an engine | Style ideas only. One film, one style |
| [facebookresearch/audiocraft](https://github.com/facebookresearch/audiocraft) | Music and sound generation | Well known | Check the model license before client work |
| [opentoonz/opentoonz](https://github.com/opentoonz/opentoonz) | 2D animation app | Well known | Hand-drawn plates |
| [heygen-com/hyperframes](https://github.com/heygen-com/hyperframes) | HTML to video | Already ours (`/hyperframes`) | Every build |

The post says 20 repos and lists 16.
