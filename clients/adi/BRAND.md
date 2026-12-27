# ADI (ADI Chain) brand kit

Read this before any ADI video. Every rule here came from a past project or a client note; the source is in brackets. Update it when a client note teaches something new.

## Who they are

ADI Chain: the regulated public chain built in Abu Dhabi. Audience: ADI followers, UAE institutions, partners. It holds regulated money, so the register is **quiet and institutional. No hype.** [UAE 55 blueprint]

## Colour

| Name | Hex | Use |
| --- | --- | --- |
| Elegant Burgundy | #3E000D | Seasonal wash and night backgrounds [Christmas 2026] |
| Pearl White | #FFFDFA | Type, wordmark [logo kit, Christmas 2026] |
| Electric Orange | #FF710A | The one accent: the year, a bar, a note [Christmas 2026] |
| Symbol orange | #FE7109 | Bottom stop of the symbol gradient [logo kit] |
| Symbol blue | #003BFF | Top stop of the symbol gradient [logo kit] |

One accent per film. The symbol gradient is a material, not a second accent.

## Type

- Display: **Staff XXX Condensed Bold**, caps. Labels: Staff XX Condensed. Body: Staff. [Brand guideline v1, Section 04]
- The Staff files in the shared kit are trial builds: swap in licensed files before any paid placement. They are not in git; copy them into a project's `assets/fonts/`. [Christmas 2026 README]
- Stand-ins for tests only: Oswald 700 (display), Inter 400 (body). Both bundled with HyperFrames.

## Logo files (`logo/`)

| File | What |
| --- | --- |
| `adi-white-fullcolor.svg` | Official lockup: gradient symbol + Pearl White wordmark, viewBox 678 x 231 |
| `adi-white-mono.svg` | Lockup, all white |
| `adi-logo-white.svg`, `adi-glyph.svg`, `adi-wordmark-white.svg` | Lockup, symbol alone, wordmark alone, cut for UI scale |
| `adi-chain-logo-white.svg` | ADI Chain lockup |

In the 678 x 231 lockup the symbol is 143.3 wide with its centre at (71.65, 115.5); the wordmark starts at x = 181 (26.7%). To pair a 3D or animated symbol with the flat wordmark, clip the lockup with `clip-path: inset(0 0 0 26.7%)` and put the symbol's centre on the slot. [Christmas tree, New Year 2027]

## Brand world

Ember field, cream condensed caps, orange accent, hairline grid, the diamond symbol. Approved social graphics use an ember field, Anton-like condensed caps and an orange bar. [UAE 55 blueprint]

## Never

- **Fireworks, confetti, glitch.** The brand guideline bans them as hype. [UAE 55 blueprint] (New Year 2027 v1 used a firework and was reworked to embers.)
- **Rotating or recolouring the symbol.** Logo misuse. [UAE 55 blueprint] A 3D symbol may have depth and light, upright and facing camera, kit colours only.
- **Skyline footage.** The client rejected it: "basic and bad, you can't tell it's ADI branded if it wasn't for the logo." [UAE 55 client note on v1]
- **A second palette** (flag stripes, festive red and green). Colour stays ADI's; the date or a line of copy carries the occasion. [UAE 55]
- Stylised uses of the mark (a sketched symbol, a 3D ornament) go to the ADI brand team before publishing. [Christmas 2026]

## Formats they post

16:9 and 9:16 MP4, 4:5 still or MP4. Seasonal greetings run 9 to 13 s, silent-safe, sign-off "From all of us at ADI." or "Built in Abu Dhabi."

## Past projects

| Project | Branch | Folder |
| --- | --- | --- |
| UAE 55th National Day story | `ccr-592b7cf9-z0zdzq` | `examples/adi-uae-55*` |
| Evolution of Money reel script | `claude/stoic-cray-w1we8j` | `projects/adi-evolution-of-money` |
| ADI x SAGINT reel | `claude/busy-bell-81l3om` | `reels/adi-sagint-9x16` |
| Christmas 2026 (live, tree, gift, samples) | `claude/stoic-faraday-vp6zp4` | `examples/adi-christmas-2026*` |
| Interviews with name cards | `claude/elegant-mendel-nyroi4` | `examples/adi-interview*` |
| New Year 2027, 3D ember field (test) | `claude/inspiring-hypatia-dz70ij` | `examples/adi-new-year-2027` |
