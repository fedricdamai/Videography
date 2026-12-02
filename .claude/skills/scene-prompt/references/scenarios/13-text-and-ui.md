# 13. Text and UI

**Use for:** titles, captions, stats, end cards, app screens, dashboards, cursors.

## Default: don't generate it

Video models misspell, change fonts mid-take, and invent buttons. Build these in code and generate only the world around them:

| What | Build with |
|---|---|
| Titles, taglines, captions, stats, end cards | `/kinetic-type` in HyperFrames |
| Product UI, phone screens, dashboards, cursors | `/stageshow` |
| Charts, maps, diagrams | `/hyperframes` |
| Logos | The real file, animated in HyperFrames |

## The hybrid that works

1. Generate the moving world with an **EMPTY ZONE** where the words or UI will go (scenario 11 for abstract, or any scenario with the zone locked).
2. Generate any screen in the scene **blank**: `the phone screen is plain dark glass with no interface, no text, no icons in every frame`.
3. Lay the type or UI on top in HyperFrames, tracked to the screen if it moves.

Example lock for step 2, inside any scenario's prompt:

```text
SCREEN LOCK: the laptop screen shows a plain, evenly lit soft-white surface with no interface, no text, no icons and no reflections of a person, in every frame; its four corners stay sharp and visible so a real interface can be placed on it later.
```

## If text must live inside the world

Some words belong to the scene: a neon sign, a word written in sand, a chalkboard. Then:

- 1 to 3 short, common words. Long or rare words fail.
- Spell it in quotes and letter by letter, name the material and the letterform style, and lock it.
- Keep the camera nearly still while the text is in frame.
- Check every frame. Have a fallback: generate the sign blank and composite the word in code.

```text
SIGN LOCK: a red neon sign on the brick wall on the LEFT reads exactly "OPEN", spelled O-P-E-N, in simple rounded tube capitals, the same word with the same four letters in EVERY frame; the letters never change, scramble, add or lose a letter.
```
