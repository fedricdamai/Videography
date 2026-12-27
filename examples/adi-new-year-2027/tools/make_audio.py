"""Write the film's sound from code: a low pad, a soft ember crackle, the gathering shimmer,
a bell chord as the symbol lands and a soft pluck on the headline.

Every cue time comes from assets/config.js, the file the picture reads, so each sound lands
on its frame. Run from the project folder:

    python3 tools/make_audio.py      # writes assets/audio/sound.wav and sound.m4a at -14 LUFS
"""
import json, os, re, subprocess, wave

import numpy as np

HERE = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
cfg_src = open(os.path.join(HERE, "assets/config.js")).read()
blob = re.search(r"// CONFIG-START\s*window\.ADI_CFG = (\{.*\});\s*// CONFIG-END", cfg_src, re.S).group(1)
CFG = json.loads(blob)
T, DUR = CFG["t"], CFG["duration"]

SR = 48000
n = int(SR * DUR)
t = np.arange(n) / SR
out = np.zeros((n, 2))
rng = np.random.default_rng(20270101)


def env(start, attack, decay, length=None):
    """Exponential-decay envelope starting at `start` seconds."""
    e = np.zeros(n)
    i0 = int(start * SR)
    m = n - i0 if length is None else min(n - i0, int(length * SR))
    tt = np.arange(m) / SR
    e[i0:i0 + m] = np.minimum(1, tt / max(attack, 1e-4)) * np.exp(-tt / decay)
    return e


def lowpass(x, cutoff):
    a = np.exp(-2 * np.pi * cutoff / SR)
    y = np.zeros_like(x); acc = 0.0
    for i in range(len(x)):
        acc = (1 - a) * x[i] + a * acc
        y[i] = acc
    return y


def add(sig, gain, pan=0.0):
    out[:, 0] += sig * gain * (1 - max(0, pan))
    out[:, 1] += sig * gain * (1 + min(0, pan))


# Pad: a warm D major 9 bed that swells when the symbol lands, then rings out.
pad_env = np.clip(t / 1.5, 0, 1) * (0.55 + 0.45 * np.clip((t - T["land"]) / 0.6, 0, 1)) * np.clip((DUR - t) / 2.5, 0, 1)
for f, g in [(73.42, 0.5), (146.83, 0.35), (220.0, 0.25), (277.18, 0.18), (329.63, 0.14)]:
    add(np.sin(2 * np.pi * f * t + 0.3 * np.sin(2 * np.pi * 0.21 * t)) * pad_env, 0.05 * g * 2)

# Embers: a soft, sparse crackle under the pad until they gather. No booms: the brand bans hype.
crackle = np.zeros(n)
for _ in range(160):
    st = 0.2 + rng.random() * (T["gather1"] - 0.2)
    i0 = int(st * SR); ln = int(0.005 * SR)
    if i0 + ln < n:
        crackle[i0:i0 + ln] += rng.standard_normal(ln) * np.exp(-np.arange(ln) / (0.001 * SR)) * (0.3 + rng.random())
crackle = lowpass(crackle, 3500)
for ch, pan in [(crackle, 0.35), (np.roll(crackle, 913), -0.35)]:
    add(ch, 0.10, pan)
add(lowpass(rng.standard_normal(n), 700) * np.clip(t / 1.0, 0, 1) * np.clip((T["land"] - t) / 1.0, 0, 1), 0.02)

# Shimmer: filtered noise and a rising glassy tone while the sparks gather.
g = np.clip((t - T["gather0"]) / (T["gather1"] - T["gather0"]), 0, 1)
g_env = np.sin(np.pi * g) ** 1.5 * (t < T["land"] + 0.2)
sh = lowpass(rng.standard_normal(n), 5200) - lowpass(rng.standard_normal(n), 900)
add(sh * g_env, 0.05)
gl_phase = 2 * np.pi * np.cumsum(1200 + 1200 * g) / SR
add(np.sin(gl_phase) * g_env * 0.5, 0.012, 0.2)

# Bell chord as the symbol lands: two soft tones a fifth apart plus a bright partial.
for f, gn in [(587.33, 1.0), (880.0, 0.7), (1174.66, 0.35), (2349.3, 0.12)]:
    add(np.sin(2 * np.pi * f * t) * env(T["land"], 0.006, 1.6), 0.07 * gn)

# Headline pluck: a soft tone on each word.
for k, f in enumerate([1174.66, 1318.51, 1760.0]):
    add(np.sin(2 * np.pi * f * t) * env(T["head"] + 0.1 * k, 0.003, 0.35), 0.03)

# Glitter twinkles in the hold.
for _ in range(14):
    s = T["fade0"] + rng.random() * (DUR - 1.5 - T["fade0"])
    f = 2600 + rng.random() * 2400
    add(np.sin(2 * np.pi * f * t) * env(s, 0.002, 0.12), 0.008, rng.random() * 1.2 - 0.6)

out *= np.clip((DUR - t) / 0.4, 0, 1)[:, None]
out /= max(1e-9, np.abs(out).max()) / 0.9

os.makedirs(os.path.join(HERE, "assets/audio"), exist_ok=True)
wav = os.path.join(HERE, "assets/audio/sound.wav")
with wave.open(wav, "wb") as f:
    f.setnchannels(2); f.setsampwidth(2); f.setframerate(SR)
    f.writeframes((out * 32767).astype("<i2").tobytes())
m4a = os.path.join(HERE, "assets/audio/sound.m4a")
subprocess.run(["ffmpeg", "-y", "-loglevel", "error", "-i", wav, "-af", "loudnorm=I=-14:TP=-1.5:LRA=11",
                "-ar", "48000", "-c:a", "aac", "-b:a", "192k", m4a], check=True)
print("wrote", m4a)
