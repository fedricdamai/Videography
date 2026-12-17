# Chimera eSIM walkthrough, 15s, v1 review

**File:** renders/chimera-esim-15s-v1.mp4 (1080x1080, 30fps, 15.0s, 1.5 MB)

## What it does
One phone, straight on, on Chimera navy with the dot grid. A white touch dot taps through Home, Apps, eSIMs, Buy, USDT, Continue. The claw pulses as the loader. Then "Payment confirmed", the eSIM card, Install. The camera pushes into the status bar: "No Service" blurs out, four bars fill in, "eSIM" appears. A hard cut lands on the Electric Blue end card with the logo, "Buy an eSIM" and the URL.

## Measured
- `hyperframes check`: 0 errors.
- Exported MP4 frames (2 fps contact sheet) match the snapshots. Nothing drifted in the render.
- Audio: 7 taps land on their onsets (0.99, 2.39, 3.80, 5.68, 7.08, 10.36 s), toast pop at 8.76, logo hit at 12.30. No clipping, true peak -3.5 dB, -9.9 LUFS integrated.

## Weakest shot
3.98 to 4.3 s, the "Buy an eSIM" screen at full size. The price is tiny until the zoom lands. The zoom fixes it, but the first 0.3 s reads as dead air.

## Warnings kept on purpose
- Phone UI text is below the size floor. This is inherent to a phone walkthrough, and the OKX references do the same.
- The claw image is reused (loader, card, end card).
- The toast slides over the "eSIMs" header as it leaves (P2).

## Not done
- No music bed. HeyGen isn't signed in, so there's no catalog. Add a licensed 128 BPM track as `<audio id="music">`; the beats are already on a 128 BPM grid.
- Post-payment screens are mocks. Nobody bought a real eSIM.
- The logo is a 211 px PNG from the web app. Swap it for the vector before the final cut.
- Sound was measured, not listened to.
