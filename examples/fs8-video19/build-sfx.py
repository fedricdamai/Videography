"""SFX track for video 19, timed to the new captions.
Samples are cut from the first draft's SFX (voice separated out with demucs).
Usage: python3 build-sfx.py <draft_no_vocals.wav> <out_sfx.wav>"""
import subprocess, sys, numpy as np
SR, DUR = 44100, 35.17
src = sys.argv[1]
raw = subprocess.run(["ffmpeg","-v","error","-i",src,"-ac","2","-ar",str(SR),"-f","f32le","-"],capture_output=True).stdout
stem = np.frombuffer(raw, np.float32).reshape(-1, 2)

def cut(a, b):
    x = stem[int(a*SR):int(b*SR)].copy()
    n_in, n_out = int(0.002*SR), int(0.015*SR)
    x[:n_in] *= np.linspace(0, 1, n_in)[:, None]; x[-n_out:] *= np.linspace(1, 0, n_out)[:, None]
    return x

# samples (draft times)
TUING = cut(6.05, 6.90)                      # rising chime
KEYS = [cut(t-0.005, t+0.075) for t in (19.005, 19.145, 19.229, 19.304, 19.464, 19.554, 19.648, 19.713, 19.803, 19.893)]
POPS = [cut(9.775, 9.98), cut(10.575, 10.78)]
HIT = cut(25.305, 25.56)                     # double click-hit

out = np.zeros((int(DUR*SR)+SR, 2), np.float32)
def put(x, t, g=1.0):
    i = int(t*SR); out[i:i+len(x)] += x*g

# typewriter: one key per word as the line types on (times = word pop-on)
typing = {
  "As an athlete,": [0.10, 0.42, 0.58],
  "And let me tell you,": [16.94, 17.12, 17.22, 17.36, 17.52],
  "The controlled movements, resistance and balance work": [19.92, 20.08, 20.38, 21.18, 21.44, 21.94, 22.22],
  "Sometimes it's about": [28.86, 29.50, 29.80],
}
k = 0
for times in typing.values():
    for t in times: put(KEYS[k % len(KEYS)], t, 0.9); k += 1

# tuing on the payoffs (line reveal times)
for t in (7.72,    # FS8,
          17.88,   # it's a lot harder than it looks!
          29.92,   # control, stability
          33.30):  # every athlete can benefit from.
    put(TUING, t - 0.01)

# pops on the three things FS8 combines
for i, t in enumerate((12.14, 13.10, 14.10)):   # Pilates, Strength Training, Mobility
    put(POPS[i % 2], t - 0.005, 0.8)

# click-hits on the cuts into the last workout stretch
for t in (24.233, 28.067): put(HIT, t - 0.01, 0.9)

out = out[:int(DUR*SR)]
subprocess.run(["ffmpeg","-v","error","-y","-f","f32le","-ar",str(SR),"-ac","2","-i","-",sys.argv[2]], input=out.tobytes(), check=True)
print("sfx peak dB", round(20*np.log10(np.abs(out).max()+1e-9), 1))
