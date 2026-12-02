# 4. Product hero

**Use for:** launch films, ads, store pages, the hero object in a brand film.

## Block map

- **Using:** Format, Viewpoint (mounted: motion-control, turntable, slider, top-down), Space (surface + background), Subject (product), Locks (PRODUCT, NO TEXT, SURFACE, LIGHT, EMPTY FRAME), Look (photoreal studio), Action (light, liquid or the product's one moving part), End, Audio (usually none)
- **Skipping:** FACE, POV, PRESENCE, EYE LINE (no person); Continuity (one take is almost always enough).

## Questions to answer

- What's the seed? A real product photo or a clean render as first frame. Text-only prompts invent the product.
- Shape, material, finish, exact colors, the one distinctive detail, scale against something known.
- What does it stand on, and what's behind it?
- The move: how many degrees, which way, constant speed? Smaller is safer: 30 to 90 degrees.
- What's the one event: a light sweep, condensation beading, a lid lifting, liquid swirling?
- Label and logo: never generated. Blank product now, real label composited in code.

## Traps

Product redraws mid-orbit; labels turn to gibberish; reflections show a studio or a person; a second copy appears; the surface changes material.

## Example

**Normal prompt:** `slow rotating shot of our new perfume bottle, luxury feel`

**Assumptions:** seeded from a clean front photo of the bottle with the label removed; 9:16 for stories and a 1:1 crop; 60-degree orbit, not 360, so the back never has to be invented; label added in HyperFrames; no audio from the model.

```text
Vertical 9:16, ONE single continuous take, 8 seconds. Motion-control camera at the height of the bottle's shoulder, ONE slow, perfectly even 60-degree orbit to the LEFT around the bottle across the whole take, constant speed, no shake, no zoom, no cut. The bottle stands alone at the exact center of a slab of polished black marble with faint grey veins; behind it, a seamless warm charcoal backdrop falling softly into darkness; nothing else is in the frame, ever.
PRODUCT LOCK: the perfume bottle in the reference image, EXACT same object in every frame: a squat square bottle of thick clear glass with softly rounded edges, a heavy base about a finger thick, pale amber liquid filling it three quarters of the way, a faceted brushed-gold cap shaped like a short octagonal column; its shape, proportions, glass thickness and liquid level never change.
NO TEXT LOCK: the bottle carries no label, no text, no logo, no engraving in any frame; the glass faces stay clean.
SURFACE LOCK: the black marble slab and the charcoal backdrop never change; no other objects appear.
LIGHT LOCK: one large soft light from the upper LEFT stays fixed in place while the camera moves; reflections on the glass and marble show only that soft white light, never a room, a window or a person.
LOOK: high-end fragrance photography in motion, crisp focus on the bottle, the backdrop gently soft, deep rich blacks, glowing amber where light passes through the liquid, a thin bright highlight tracing each glass edge, a soft reflection of the bottle in the marble below it; no glare blowouts, no CGI sheen, no lens flare.
ACTION: 0-3s the camera begins its orbit; light glows through the amber liquid and throws a warm patch of amber light onto the marble to the RIGHT of the bottle. 3-6s as the orbit continues, a bright highlight slides slowly across the faceted gold cap, facet by facet, from LEFT to RIGHT. 6-8s the orbit eases to a gentle stop; the amber patch on the marble settles.
Final frame: the bottle centered, seen at a three-quarter angle, the gold cap catching one bright highlight on its LEFT facets, a warm amber glow on the marble at its RIGHT, the base reflected in the stone.
AUDIO: none.
```

**Why it holds:** the orbit is 60 degrees so the model never invents the back; NO TEXT is a lock, not a hope; reflections are told what to show; the light stays fixed while the camera moves, which is what makes highlights travel.
