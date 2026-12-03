# Reference libraries: faces, costumes, poses

Three free galleries of AI-made reference images, for character creation, wardrobe and pose. All three are in Japanese and run by Japanese creators. Contents counted on 2026-12-03 from each site's own data; they grow.

| Library | URL | What | Use it for |
|---|---|---|---|
| **Face** | https://ai-portrait-gallery.pages.dev/ | 1,499 fictional AI faces: 893 **face** (front-on, 1122×1402, about 4:5) and 606 **styling** (outfit, hair texture and mood, 1597×2000) | The identity reference for a new character |
| **Costume** | https://ai-costume-gallery.pages.dev/ | 1,407 outfit-only images, no person (2:3) | The wardrobe reference |
| **Pose** | https://ai-pose-gallery.pages.dev/ | 288 poses, each from 5 angles (front, above, below, side, three-quarter): 1,439 grey faceless mannequin line drawings (3:4) | The pose and camera-angle reference |
| **Pose depth** | https://ai-pose-depth-gallery.pages.dev/ | The same poses as depth maps (white is nearer), 3:4 | Depth control in tools that take a depth reference (ControlNet Depth and similar). Fingers and crossed legs come out weak |

## Licenses and site rules (read before every use)

| | Face | Costume | Pose and pose depth |
|---|---|---|---|
| License | **CC0 1.0** | Free to use in your own work, commercial included (not CC0) | Same as costume |
| Edit, commercial use | Yes | Yes | Yes |
| Credit | Not needed | Not needed | Not needed |
| Redistributing the image files | The site **asks** you not to | **Banned** (originals and edited copies) | **Banned** |
| Bulk or automated download | Not addressed; don't | **Banned**, tools included | **Banned**, tools included |
| Banned uses | Impersonating real people; anything against public order and decency | Depicting real people or **minors**; anything against public order and decency | Same as costume |

What that means here:

- **Download one image at a time, by hand, only the ones you'll use.** Never script a scrape of these sites. The pose and costume sites ban it by name.
- **Never commit the images.** Downloaded references go in a project's `refs/` folder, which is in `.gitignore`. Record the **ID** in the persona sheet or shot list instead, so anyone can fetch the same image again.
- No warranty: the costume site checks for brand look-alikes but doesn't guarantee there are none. Glance at the outfit for a recognizable logo or signature design before using it.

## Why we link to the sites and don't keep a copy

Everything else from outside (animation libraries, agent skills) has a pinned copy in `vendor/`. These galleries don't, on purpose:

- **The pose, depth and costume sites ban bulk downloads and redistribution by name.** A repo copy is both.
- **The mirror at github.com/anhao/ai-pose-gallery-zh** (checked 2026-12-03, commit `8b6243f`) is a 1.2 GB copy of all four galleries plus extra costume sets. Its own LICENSE says the images **aren't** under its MIT license, belong to the original creator, are **not for commercial use**, and will be taken down if the creator objects. Our work is commercial, so we don't use its images. Its code (a Chinese-language browser, a ComfyUI node pack, a three-reference "studio" that sends images to outside image APIs) is MIT, but we don't need it and haven't reviewed it for use.
- **The face library is CC0,** so keeping a copy would be legal, but the site asks people not to redistribute the files. We keep only the images we actually use, in gitignored `refs/` folders.

If a site disappears, the IDs in our persona sheets still say what each character was built from, and the approved character still and turnaround sheet (which we made, and which do go in the project) carry the look forward.

## How each one fits the workflow

### Face: identity reference

Use it in `character-and-ugc.md` stage 3, in place of describing a face from nothing.

1. Filter by hair length. Counts: short 727, medium 376, semi-long 260, long 136.
2. Pick a **face** image to lock identity, plus a **styling** image if the hair texture or mood matters.
3. **Write the identity string from the image.** Describe what you actually see: face shape, skin, eyes, brows, hair and the one mark. The prompt text and the reference image must agree, or the model splits the difference.
4. Generate the character still with the face as the reference (`media-use generate --type image --reference refs/face-<id>.png`). Then build the turnaround sheet from that still (`stills.md`).
5. In the persona sheet, record: `Face source: ai-portrait-gallery <id> (CC0)`.

Know before you pick:

- **These faces are public.** Anyone can use the same one. For a recurring brand character, make it yours: edit the face in stage 3 (hair colour, the one mark, glasses, a different age or build), so the character isn't a copy of a stock face others are posting.
- **Every subject must read as a clear adult.** Many faces look young. Set the age in the identity string (`a fictional woman in her late 20s`). If the output reads as a teenager, reject it.
- They're fictional, so the likeness rule in CLAUDE.md isn't triggered. The **FTC testimonial and AI-label rules still apply**: a stock face is still an AI brand character, never a customer.

### Costume: wardrobe reference

- Categories and ID prefixes: spring `SPR` 215, summer `SUM` 254, autumn `AUT` 244, winter `WIN` 253, party `PTY` 48, swimwear `SWM` 54, lingerie `LNG` 199, sexy `SXY` 140.
- **For this repo's work, use SPR, SUM, AUT, WIN and PTY.** Use SWM only when the brief is swimwear. Leave LNG and SXY alone.
- The search box takes IDs and English keywords (`denim`, `lace`, `trench`). Each outfit's keyword list is a good first draft of the WARDROBE line: `ivory frill knit, denim mini skirt, coat, socks, white sneakers` becomes a pinned line with colours, fit and screen sides (`expansion.md` habits).
- Pass the outfit as a second reference next to the approved character still: "the same woman as image 1, wearing exactly the outfit in image 2". That's an edit, not a fresh prompt (`stills.md`).
- For a series: lock 2 or 3 costume IDs as the character's approved outfits in the persona sheet.

### Pose: pose and angle reference

- Four lines: full-body standard (`full_single_…`, 73 poses), full-body sexy (`full_sexy_…`), upper-body (`upper80v2_…`, 80 poses) and two-person (`2人絡み`).
- **For this repo's work, use full-body standard.** Its groups: standing 70, sitting 70, kneeling 50, lying 45, side-sitting 40, crouching 30, leaning forward 30, arching back 15, twisting 15. Of the upper-body line, only the "cute" group (`かわいい系`) fits brand work. **Leave the sexy line, the other upper-body groups and the two-person line alone:** much of it is sexual.
- **Need tighter pose control?** Use the depth version of the same pose ID from the depth gallery in a tool that takes a depth reference.
- **The five angles are the shot-variety tool.** One pose seen from above, below, the side and three-quarter gives a set of camera setups for the same moment (`stills.md` shot variety). Write the angle into the shot line too (`from slightly above`, `low angle from below`).
- Pass the mannequin as a pose reference alongside the character sheet. Say in the prompt that it's **only for pose**: "match the body pose in image 3 exactly; take the face, hair and clothes from image 1; ignore the grey mannequin's style." Otherwise grey line-art can bleed into the render.

## Persona-sheet rows to add

| Field | Example |
|---|---|
| Face source | ai-portrait-gallery `f009cba9893`, then edited: hair to chestnut, beauty mark added RIGHT of the lips |
| Approved outfits | ai-costume-gallery `AUT-0012`, `WIN-0040` |
| Signature poses | ai-pose-gallery `full_single_P014` (front, diagonal) |
| Local files | `refs/` (gitignored; never committed) |

The IDs in this example table only show the format. Pick real ones from the sites.
