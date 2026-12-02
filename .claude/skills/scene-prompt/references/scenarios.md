# Scenario playbooks

Pick one per shot. Each says what the shot is for, which viewpoint fits, what the identity string must carry, the locks, the beat shape, the traps, and a template to fill. Brackets are slots. Never combine two scenarios in one generation; join them with a cut instead.

| # | Scenario | Subject | Viewpoint | Biggest risk |
|---|---|---|---|---|
| 1 | POV / handheld with a person | Person | Held | Holder appears, face drifts |
| 2 | Talking to camera | Person | Mounted | Lips, hands, eye line |
| 3 | Two people, one scene | People | Mounted or held | They swap faces or sides |
| 4 | Product hero | Object | Mounted or virtual | Product redrawn, label garbled |
| 5 | Macro, food and materials | Material | Mounted | Physics look fake |
| 6 | Landscape and establishing | Place | Mounted (drone, crane, tripod) | Geography melts, people appear |
| 7 | Action and vehicles | Body or machine | Mounted or held tracking | Limbs and wheels break |
| 8 | 3D animated character | Character | Virtual | Style drifts toward a default look |
| 9 | 2D, illustrated, anime-style, painterly | Drawing | Flat or virtual | Line and palette wobble |
| 10 | Stop-motion and clay | Puppet or object | Mounted (locked) | Too smooth, looks CGI |
| 11 | Abstract loops and motion backgrounds | Shapes, light, fluid | Virtual or flat | Mush, no loop |
| 12 | Morphs, transitions, match cuts | Two states | Any, locked | Wrong in-between |
| 13 | Text and UI | Words, screens | Flat | Models misspell and garble |

---

## 1. POV / handheld with a person

**For:** intimate, UGC, "filmed by a friend", lifestyle, social ads.
**Viewpoint:** held. Name the holder, distance and one move: `the camera IS her friend, about one meter away, gentle sway`.
**Identity string:** face origin, one mark and its side, hair, the one worn prop, two layers of clothing.
**Locks:** SUBJECT, FACE, the worn PROP, POV (which parts of the holder may enter, from where), SPACE (where she stays), REALISM, PRESENCE once contact starts.
**Beats:** talk or look, then one arrival (a hand, an object), then the reaction.
**Traps:** holder's face appears; selfie framing; subject walks into the depth; contact broken by a seam.
**Template:**

```text
[Aspect], ONE single continuous take, [N] seconds. [Holder]-POV handheld phone video [time, place]: the camera IS [holder] standing [distance] in front of [her/him], [one move]; [she/he] is NOT holding the camera. [Subject position] with [thing] on the LEFT, [anchor object] beside [her/his] head, [thing] on the RIGHT; [she/he] stays in this spot the WHOLE video.
SUBJECT LOCK: [identity string].
FACE LOCK: [her/his] face never changes from the first frame to the last.
[PROP] LOCK: [prop] stays [state] in every frame.
POV LOCK: the only part of [holder] that may enter frame is [part], from the [edge].
REALISM LOCK: real phone video, [light source], soft focus, natural skin texture; no studio light.
PERFORMANCE: 0-[a]s [verb, detail]. [a]-[b]s [verb, detail]. [b]-[N]s [verb, detail].
Final frame: [framing, expression, every hand and prop].
AUDIO: [speech, language, tone]; [room tone]; no music.
```

## 2. Talking to camera

**For:** presenters, founders (with permission or fictional), explainers, avatar shots.
**Viewpoint:** mounted. `tripod, locked off, eye level, medium close-up`. No holder. Optional: `very slow push-in`.
**Identity string:** as scenario 1, plus the background behind them, since it fills half the frame.
**Locks:** FACE, EYE LINE (`looks straight into the lens in every frame`), HANDS (`hands rest below frame` or one simple gesture), SPACE (`stays seated`), BACKGROUND.
**Beats:** one line per beat. Keep speech under about 2.5 words per second. A pause at the end for the cut.
**Traps:** lips smear on long lines; hands grow fingers while talking; eyes drift off lens; background shifts between generations.
**Better path:** for a real script, generate a silent performance and fix the mouth after with `media-use generate --type lipsync`, or use `--type avatar` with a permissioned photo.
**Template:**

```text
[Aspect], ONE single continuous take, [N] seconds. Tripod, locked off at eye level, medium close-up, [no move | very slow push-in]. [He/She] sits [position] in [room], [anchor object] behind [his/her] LEFT shoulder, [window/light] on the RIGHT.
SUBJECT LOCK: [identity string].
FACE LOCK: [his/her] face never changes.
EYE LINE LOCK: [he/she] looks straight into the lens in every frame.
HANDS: [both hands rest on the desk, still | one open-palm gesture at [time] only].
LOOK: [camera type, e.g. clean mirrorless video], [key light, e.g. soft window light from the RIGHT], natural skin texture.
PERFORMANCE: 0-[a]s says "[line]". [a]-[b]s says "[line]". [b]-[N]s pauses, small nod, mouth closed.
Final frame: [framing], mouth closed, eyes on lens.
AUDIO: [voice, tone, accent]; quiet room; no music.
```

## 3. Two people, one scene

**For:** dialogue, couples, customer and staff, handoffs.
**Viewpoint:** mounted (`two-shot from a tripod at the end of the table`) or held (`operator over his shoulder`). Decide whose side the camera is on and keep it.
**Identity string:** one per person, each tied to a screen side: `on the LEFT, the man: ...`, `on the RIGHT, the woman: ...`. Make them different in two obvious ways (hair color, clothing color) so the model can't merge them.
**Locks:** SIDES (`he stays on the LEFT, she on the RIGHT, in every frame`), FACE for each, EYE LINE (who looks at whom), one PROP if it passes between them.
**Beats:** one person acts per beat. Simultaneous action invites merged bodies.
**Traps:** faces swap or average together; they switch sides; a passed object duplicates.
**Seam:** before the handoff or touch, never during.

## 4. Product hero

**For:** launches, ads, e-commerce, the "hero object" in a brand film.
**Viewpoint:** mounted or virtual. `motion-control rig, slow 90-degree orbit`, `turntable, camera locked`, `slider, left to right`, `top-down, locked`. No holder.
**Identity string:** shape, material and finish, exact colors, the one distinctive detail (a notch, a stitch, a cap), scale against something known.
**Locks:** PRODUCT (`EXACT same object in every frame, shape and proportions never change`), SURFACE (what it sits on), NO TEXT (`the product carries no printed text or logo`; add the real label in code), LIGHT direction.
**Seed:** start from a real product photo or a clean render as the first frame. Text-only prompts invent the product.
**Beats:** one reveal or one interaction (light sweeps across, water beads, lid lifts). The product is the only thing that moves, or the only thing that stays still.
**Traps:** product redraws mid-orbit; labels turn to gibberish; reflections show a studio or a person; extra copies of the product appear.
**Template:**

```text
[Aspect], ONE single continuous take, [N] seconds. [Rig and move, e.g. motion-control camera, one slow 60-degree orbit LEFT around the product, constant speed]. The product stands at the center of [surface], [background, e.g. seamless warm-grey paper], nothing else in frame.
PRODUCT LOCK: the [product] in the reference image, EXACT same object in every frame: [shape], [material and finish], [colors], [distinctive detail]; its shape and proportions never change.
NO TEXT: the product carries no printed text, label or logo in any frame.
LOOK: high-end product photography in motion, [one key light, e.g. large softbox from the upper LEFT], soft shadow falling RIGHT, crisp focus on the product, background slightly soft.
ACTION: 0-[a]s [e.g. a slow band of light slides across the surface from LEFT to RIGHT]. [a]-[N]s [e.g. the camera settles, the product catches a highlight on its edge].
Final frame: [angle], product centered, [highlight state].
AUDIO: none.
```

## 5. Macro, food and materials

**For:** pours, splashes, textures, cooking, cosmetics, fabric.
**Viewpoint:** mounted, very close. `macro lens on a slider`, `locked top-down`. Say the scale: `fills the frame, about 5 cm across`.
**Identity string:** the material's look (viscosity, color, translucency, grain), the vessel or surface.
**Locks:** PHYSICS (`the liquid behaves like real [honey]: slow, thick, folding over itself`), SCALE, VESSEL (shape never changes).
**Beats:** one physical event per take. A pour, a drip, a sizzle, a fold. Name the speed: `real time` or `slow motion, 120 fps feel`.
**Traps:** liquid behaves like jelly or smoke; scale jumps; food looks plastic; steam loops visibly.

## 6. Landscape and establishing

**For:** openers, location cards, time passing, mood.
**Viewpoint:** mounted. `drone at 60 m, slow forward drift`, `crane rising over the rooftops`, `tripod, locked, time-lapse`.
**Identity string:** the place's 4 to 6 fixed features in screen positions: `the river curves from the lower-LEFT to the upper-RIGHT, the red-roofed church on the RIGHT bank, hills on the horizon`.
**Locks:** GEOGRAPHY (`the river, church and hills keep their positions relative to each other in every frame`), EMPTY (`no people, no cars` if wanted), TIME (`light stays golden-hour` or `day turns to night evenly across the take`).
**Beats:** often one beat: the move itself. Add one environmental change (fog lifts, lights come on).
**Traps:** buildings melt during the move; the horizon tilts; people or birds appear as smears; a time-lapse flickers.

## 7. Action and vehicles

**For:** sport, running, dance, cars, bikes, anything fast.
**Viewpoint:** mounted tracking (`car-mounted camera alongside at the same speed`, `low dolly tracking left with the runner`) or held (`operator running behind`). Match the camera's speed to the subject's and say so.
**Identity string:** the body or machine (outfit and number, or make-neutral vehicle shape and color, wheel count).
**Locks:** ANATOMY (`two arms, two legs, natural joints in every frame`) or MECHANICS (`four wheels, all touching the road, turning forward`), DIRECTION (`moves LEFT to RIGHT the whole take`), SPEED.
**Beats:** one action, start to end. A jump is take-off, peak, landing, not three jumps.
**Traps:** limbs fuse at speed; wheels spin backwards or detach; direction flips; motion blur turns into smear.
**Tip:** slow motion is easier for models than real-time fast action. Real brand cars and logos are off-limits; describe a generic vehicle.

## 8. 3D animated character

**For:** mascots, explainers, stylized brand worlds.
**Viewpoint:** virtual. Any rig move, plus moves no real camera can make (`the camera glides through the keyhole`). Still one move per take.
**Identity string:** proportions (`head one third of body height`), materials (`soft matte clay-like skin`, `felt`, `glossy plastic`), colors as exact as you can (`mustard yellow body, teal scarf`), the one silhouette feature (`one bent antenna`).
**Look:** name the medium's rules, not a studio: `stylized 3D animation, soft global illumination, subsurface scattering on skin, rounded shapes, no outlines`. Never mix with photoreal words.
**Locks:** STYLE (`same 3D style and materials in every frame`), CHARACTER (proportions and silhouette never change), PALETTE.
**Beats:** animation reads in poses. Write the key pose per beat: `0-2s crouches, ears flat. 2-4s springs up, arms wide`.
**Traps:** drifts toward a generic big-studio look; proportions creep; extra fingers; style turns semi-realistic mid-take.
**Seed:** a character sheet or a still in the exact style, as first frame or reference.

## 9. 2D, illustrated, anime-style, painterly

**For:** explainers, music videos, editorial, mood pieces.
**Viewpoint:** flat (`a flat 2D frame, no camera move, only the drawing animates`) or virtual with parallax (`slow multiplane parallax push, foreground moves faster than background`).
**Look:** the medium and its rules: line (`thick uneven ink outlines`, `no outlines`), fill (`flat color, no gradients`, `watercolor washes, paper texture visible`), frame rate feel (`animated on twos, slightly steppy`), palette (`five colors only: ...`). Describe the technique; never name a living artist or a specific studio's look.
**Locks:** STYLE, PALETTE (`only these colors in every frame`), LINE (`outline weight never changes`), CHARACTER if there is one.
**Beats:** pose to pose, like scenario 8, or one environmental motion (rain, wind in grass, smoke).
**Traps:** line weight and palette wobble frame to frame; the style slides toward a generic anime or a 3D look; backgrounds boil.

## 10. Stop-motion and clay

**For:** handmade, playful, tactile brand worlds.
**Viewpoint:** mounted, locked. `locked-off camera on a tabletop set`. Real stop-motion rarely moves the camera; if it does, `slow, steppy dolly`.
**Look:** `stop-motion animation at 12 frames per second, visible fingerprints on the clay, slight frame-to-frame jitter, miniature set, tiny depth of field, practical lamps`. The imperfections are the style; ask for them.
**Locks:** STYLE (`stays stop-motion with clay texture in every frame, never smooth CGI`), CHARACTER, SET.
**Traps:** motion comes out buttery smooth and the shot reads as CGI. The fix is the frame-rate line and the jitter line.

## 11. Abstract loops and motion backgrounds

**For:** backgrounds under type, transitions, ambient brand loops, music visuals.
**Viewpoint:** virtual (`camera drifts slowly forward through the forms`) or flat (`flat frame, no camera move`).
**Subject:** the forms and the one material: `soft glass ribbons`, `ink diffusing in water`, `particles flowing along invisible curves`, `iridescent fluid`. One material, like the creative-director budget.
**Composition:** where the energy sits and where it doesn't: `motion concentrated on the RIGHT third; the LEFT two thirds stay calm and dark for text`. This is the whole point when type goes on top.
**Look:** palette (2 to 3 named colors plus a background), light (`backlit, rim glow`), texture (`smooth`, `grainy`).
**Locks:** PALETTE, EMPTY ZONE (the calm area stays calm in every frame), NO TEXT, LOOP (`the last frame matches the first frame; motion is cyclical`).
**Traps:** mush (too many forms, no focal flow); hidden faces or letters appear; colors creep; the loop jumps.
**Loop tip:** many models take a last frame. Give the first frame as both first and last, or crossfade the seam in HyperFrames.

## 12. Morphs, transitions, match cuts

**For:** turning one thing into another, product-to-world transitions, before and after.
**Viewpoint:** whatever both states share, locked or one shared move. Shared framing is what sells the match.
**Input:** a first frame and a last frame, made to match in composition: same position, size and angle of the main shape.
**Prompt:** describe only the journey. `the coffee cup's rim widens and flattens into the round frame of the window; the steam becomes the clouds outside; one continuous transformation, no cut, no fade`.
**Locks:** COMPOSITION (`the main shape stays centered and the same size throughout`), ONE PATH (name what becomes what).
**Traps:** the model fades instead of morphing; it invents a third object in between; scale pumps.
**Seam:** a morph is its own generation. Never split one across two.

## 13. Text and UI

**For:** titles, captions, stats, end cards, product screens.
**Default: don't generate it.** Route to `/kinetic-type` for type and `/stageshow` for UI. Models misspell, change fonts mid-take and invent buttons.
**If it must be in-world** (a neon sign, words written in sand, a chalkboard), keep it to 1 to 3 short, common words in quotes, give the material and font style, lock it (`the word "OPEN" in red neon, spelled exactly O-P-E-N, in every frame`), and check every frame. Plan a fallback: generate the scene with a blank sign and composite the words in code.
**Hybrid that works:** scenario 11 for the moving background with an EMPTY ZONE, then type on top in HyperFrames.
