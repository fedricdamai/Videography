"""Mix the film's sound effects into one track, timed to the knife.

Reads sound/cues.json (written by sound/cues.mjs from assets/timing.js) and the clips in
.media/audio/sfx/, writes assets/audio/slice-sfx.wav. Every hit is placed so its loudest
moment lands one frame after the picture it belongs to.

    node sound/cues.mjs && python3 sound/mix.py
"""
import json
import subprocess
import sys
from pathlib import Path

import numpy as np

ROOT = Path(__file__).resolve().parent.parent
SR = 48000
FPS = 30
SFX = ROOT / ".media" / "audio" / "sfx"


def load(name):
    raw = subprocess.run(
        ["ffmpeg", "-v", "error", "-i", str(SFX / name), "-f", "f32le", "-ac", "1", "-ar", str(SR), "-"],
        check=True, capture_output=True,
    ).stdout
    x = np.frombuffer(raw, dtype=np.float32).copy()
    peak = int(np.argmax(np.abs(x)))
    return x / (np.max(np.abs(x)) + 1e-9), peak


def resample(x, rate):
    """Play `x` at `rate` (pitch and speed together)."""
    if abs(rate - 1) < 1e-4:
        return x
    n = int(len(x) / rate)
    return np.interp(np.arange(n) * rate, np.arange(len(x)), x).astype(np.float32)


def hash01(i, j=0):
    h = (i * 374761393 + j * 668265263) ^ 0x5BD1E995
    h = (h * 1274126177) & 0xFFFFFFFF
    return ((h ^ (h >> 16)) & 0xFFFFFFFF) / 4294967296


cues = json.loads((ROOT / "sound" / "cues.json").read_text())
DURATION = float(cues["duration"])
out = np.zeros((int(SR * DURATION), 2), dtype=np.float32)


def place(clip, peak, t_hit, gain, pan=0.0, rate=1.0):
    """Add `clip` so its peak sounds one frame after t_hit."""
    x = resample(clip, rate)
    p = int(peak / rate)
    start = int((t_hit + 1 / FPS) * SR) - p
    a, b = max(0, start), min(len(out), start + len(x))
    if b <= a:
        return
    seg = x[a - start : b - start] * gain
    out[a:b, 0] += seg * np.sqrt(0.5 * (1 - pan))
    out[a:b, 1] += seg * np.sqrt(0.5 * (1 + pan))


slash, slash_pk = load("sfx_001.mp3")  # "Deep Cut / Slash / Gash"
chop, chop_pk = load("sfx_002.mp3")  # "knife_chop.wav" (CC BY 3.0)
swish, swish_pk = load("sfx_003.mp3")  # "Knife Swish 1.wav"
whoosh, whoosh_pk = load("whoosh-short.mp3")  # bundled
impact, impact_pk = load("impact-bass-2.mp3")  # bundled


for p in cues["passes"]:
    cuts = p["cuts"]
    n = len(cuts)
    k = p["k"]
    fine = p["fine"]
    # the knife swinging into position
    place(swish, swish_pk, p["t0"] + 0.25, 0.16, pan=-0.2 if k % 2 else 0.2, rate=0.9 + 0.1 * hash01(k, 3))
    if not p["drag"]:
        # one press per line: the blade sinks, bottoms out on the board
        g = 0.8 if n <= 2 else 0.6
        for i, t in enumerate(cuts):
            place(slash, slash_pk, t - 0.05, g, rate=0.82 + 0.06 * hash01(k, i) + 0.04 * (n > 2))
            place(chop, chop_pk, t, g * 0.75, rate=0.9 + 0.06 * hash01(i, k))
    else:
        # pressed once and dragged: a fast run of small cuts, brighter as the cells shrink
        place(chop, chop_pk, cuts[0] - 0.12, 0.4, rate=1.0)
        g = (0.45 if n <= 8 else 0.34 if n <= 16 else 0.24) * (0.75 if fine else 1.0)
        rate_base = 0.95 + 0.05 * min(k, 14)
        last = -1.0
        for i, t in enumerate(cuts):
            if t - last < 0.028:
                continue
            last = t
            j = hash01(i, k)
            clip, pk = (slash, slash_pk) if j < 0.7 else (chop, chop_pk)
            place(clip, pk, t, g * (0.8 + 0.4 * hash01(k, i)), pan=(j - 0.5) * 0.5, rate=rate_base + 0.12 * hash01(i, i + k))

# the payoff: the logo goes crisp and the corners round off
settle = cues["settle"]
place(whoosh, whoosh_pk, settle - 0.05, 0.35, rate=0.9)
place(impact, impact_pk, settle + 0.05, 0.1)

# fade the tail and keep headroom; loudness is set by ffmpeg below
tail = int(SR * 1.2)
out[-tail:] *= np.linspace(1, 0, tail)[:, None]
out /= max(1e-9, np.max(np.abs(out))) / 0.9

dst = ROOT / "assets" / "audio"
dst.mkdir(parents=True, exist_ok=True)
tmp = dst / "slice-sfx.raw.wav"
pcm = (np.clip(out, -1, 1) * 32767).astype("<i2")
import wave

with wave.open(str(tmp), "wb") as w:
    w.setnchannels(2)
    w.setsampwidth(2)
    w.setframerate(SR)
    w.writeframes(pcm.tobytes())
subprocess.run(
    ["ffmpeg", "-v", "error", "-y", "-i", str(tmp), "-af", "loudnorm=I=-16:TP=-1.5:LRA=11", "-ar", str(SR), str(dst / "slice-sfx.wav")],
    check=True,
)
tmp.unlink()
print("wrote", dst / "slice-sfx.wav", file=sys.stderr)
