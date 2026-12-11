"""Original audio for the ADI Christmas greeting: a warm pad, one music-box chime per row of
lights (rising), a bell chord when the ADI star lands, a low chime under the logo.
Synthesized from scratch, so it is cleared for use. Run: python3 audio/make_audio.py"""
import wave, numpy as np
SR, DUR = 48000, 12.0
t = np.arange(int(SR * DUR)) / SR
mix = np.zeros_like(t)
hz = lambda m: 440 * 2 ** ((m - 69) / 12)

def env(start, attack, decay):
    x = t - start
    e = np.where(x < 0, 0, np.minimum(x / attack, 1) * np.exp(-np.maximum(x - attack, 0) / decay))
    return e

def chime(start, midi, gain=0.22, decay=1.1):
    f = hz(midi)
    tone = (np.sin(2*np.pi*f*t) + 0.35*np.sin(2*np.pi*f*4.0*t)*env(start, 0.002, decay*0.25)/np.maximum(env(start,0.002,decay),1e-9)
            + 0.12*np.sin(2*np.pi*f*2.0*t))
    return gain * tone * env(start, 0.003, decay)

def bell(start, midi, gain=0.16, decay=3.2):
    f = hz(midi)
    partials = [(1.0, 1.0), (2.0, 0.5), (2.76, 0.32), (5.4, 0.16), (8.93, 0.08)]
    out = sum(a*np.sin(2*np.pi*f*r*t) * env(start, 0.004, decay / (1 + r*0.35)) for r, a in partials)
    return gain * out

# Pad: D major add9, soft, slow in, slow out.
pad = sum(np.sin(2*np.pi*hz(m)*t + i) * (0.5 if m < 55 else 0.3) for i, m in enumerate([50, 57, 62, 66, 69, 76]))
pad *= np.clip(t / 3.0, 0, 1) ** 1.5 * np.clip((DUR - t) / 2.5, 0, 1)
lfo = 0.85 + 0.15 * np.sin(2*np.pi*0.23*t)
mix += 0.035 * pad * lfo

# Rows of lights at 3.45, 3.75, 4.05, 4.35, 4.65s: D5 E5 F#5 A5 B5.
for at, m in zip([3.45, 3.75, 4.05, 4.35, 4.65], [74, 76, 78, 81, 83]):
    mix += chime(at, m)
# Star lands at 5.0s: bell chord D6 A5 F#5.
for m, g in [(86, 0.16), (81, 0.12), (78, 0.1)]:
    mix += bell(5.02, m, g)
# Logo at 8.2s: one low soft chime. Light wave at 9.4s: a quiet high sparkle.
mix += chime(8.22, 62, 0.16, 1.8)
for k, m in enumerate([86, 88, 90, 93, 95]):
    mix += chime(9.4 + k*0.12, m, 0.05, 0.6)

# Simple stereo room: a short delayed copy on each side.
d1, d2 = int(0.023*SR), int(0.031*SR)
L = mix + 0.25*np.concatenate([np.zeros(d1), mix[:-d1]])
R = mix + 0.25*np.concatenate([np.zeros(d2), mix[:-d2]])
st = np.stack([L, R], 1)
st *= 10 ** (-1.5/20) / np.max(np.abs(st))
fade = np.clip((DUR - t) / 0.3, 0, 1)[:, None]
st *= fade
with wave.open("assets/audio/chimes.wav", "wb") as w:
    w.setnchannels(2); w.setsampwidth(2); w.setframerate(SR)
    w.writeframes((st * 32767).astype("<i2").tobytes())
print("wrote assets/audio/chimes.wav")
