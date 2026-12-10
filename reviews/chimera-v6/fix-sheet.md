# Chimera Swaps — v5 → v6 fix sheet

Source reviewed: `Chimera Swaps v5 (1).mp4` — 23.6s, 1920×1080, 25fps.
Feedback actioned: "more clean, more appealing, clear and elegant graphics" + "refine the key, look at the options sharp edges".

## Ship-blockers

| # | Time | What's wrong | Fix |
|---|------|--------------|-----|
| 1 | 9.6–12.0 | **"Recieve USDT via Ethereum" is misspelled.** It's on screen for 2.4s at headline size. | "Receive USDT". Proof every UI string before the next render. |
| 2 | 7.0–9.5 | **The key doesn't read as a key.** It's a mosaic of tiny `$` glyphs: chunky aliased edges, shape cropped off-frame, and dollar signs are the wrong symbol for self-custody (keys mean security, not money). | Single clean vector key, cut-out bow, rounded teeth, soft specular sweep. Fully inside frame. See `v6-key.png`. |
| 3 | 9.6–14.0 | **The option cards have hard edges.** Near-square corners, a hard white bevel down two sides, extreme perspective skew, and a stock photo of a ceiling showing through the card body. | 30px radius, 1px inner hairline instead of the bevel, flat dark surface, rotation cut from ~18° to ~11°. See `v6-deposit-card.png`. |

## Clean-up pass

| # | Time | Issue | Fix |
|---|------|-------|-----|
| 4 | 0.0–2.4 | Halftone BTC coin is low-resolution and dirty; dot grid is visibly pixelated at 1080p. | Re-render the coin at 2× and halve the dot pitch, or drop the halftone and use the clean 3D coin already used at 2.6s. |
| 5 | 14.4 | Wipe column is bright **green** `$` glyphs against an all-blue film. One frame of colour that belongs to no other shot. | Match the wipe to the blue ramp, or cut to a straight push. |
| 6 | throughout | Background dot screen buzzes — the pitch is close enough to the pixel grid that it shimmers on motion. | Pitch up to 7px, opacity down to ~50%, soft-light blend. Already applied in both v6 frames. |
| 7 | 7.0–9.5 | "Your keys" / "Keep them safe." splits one idea over two shots and the type sits mid-left with no anchor. | One shot: "Your keys. Your coins." with a supporting line. Buys ~1s back. |
| 8 | 16.2 | The `- 0.9 USDT` tag is a rotated sticker with a hard outline — a different design language from every other element. | Same pill treatment as the "Ethereum" chip on the card. |

## What's already working — don't touch

- Pay invoice card at 19.5s. Clean radius, honest hierarchy, real numbers. This is the quality bar for shots 2 and 3.
- End card at 22.5s. Logo, two-line statement, one button.
- Pace. 23.6s for 11 beats is right.

## Files

- `v6-key.png` — refined key shot, 1920×1080
- `v6-deposit-card.png` — refined option card, 1920×1080
- `compare-key.png`, `compare-card.png` — v5 above, v6 below
- `key.html`, `card.html` — the source, render at 1920×1080
