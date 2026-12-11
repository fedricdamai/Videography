"""Version B sound: new VO + synthesized SFX (no samples, no licences).
Usage: python3 build-sound.py <new_vo.mp4> <out.wav>"""
import subprocess, sys, numpy as np
SR, DUR = 48000, 37.6
rng = np.random.default_rng(19)
raw = subprocess.run(["ffmpeg","-v","error","-i",sys.argv[1],"-vn","-ac","2","-ar",str(SR),"-f","f32le","-"],capture_output=True).stdout
vo = np.frombuffer(raw, np.float32).reshape(-1, 2)[:int(35.17*SR)]
mix = np.zeros((int(DUR*SR), 2), np.float32); mix[:len(vo)] += vo
fx = np.zeros_like(mix)

def t(n): return np.arange(n) / SR
def bandnoise(n, lo, hi):
    X = np.fft.rfft(rng.standard_normal(n)); f = np.fft.rfftfreq(n, 1/SR)
    X[(f < lo) | (f > hi)] = 0; y = np.fft.irfft(X, n); return y / (np.abs(y).max() + 1e-9)
def put(x, at, g, pan=0.0):
    i = int(at*SR); x = x[: len(fx) - i]
    fx[i:i+len(x), 0] += x * g * (1 - pan); fx[i:i+len(x), 1] += x * g * (1 + pan)

def thump(n=int(0.35*SR)):            # sub hit: 70->42 Hz sine, fast decay, tiny click
    tt = t(n); f = 42 + 28*np.exp(-tt*30); ph = 2*np.pi*np.cumsum(f)/SR
    return np.sin(ph)*np.exp(-tt*11) + 0.15*bandnoise(n, 2000, 6000)*np.exp(-tt*120)
def riser(d):                          # filtered noise swell, brightening
    n = int(d*SR); tt = t(n); y = np.zeros(n); seg = 2048
    for k in range(0, n, seg):
        p = k / n; y[k:k+seg] = bandnoise(seg, 300 + 3000*p**2, 1200 + 7000*p**2)[: n-k]
    return y * (tt/d)**2.2
def whoosh_down(d=0.9):                # air falling away into slow motion
    n = int(d*SR); tt = t(n); y = np.zeros(n); seg = 2048
    for k in range(0, n, seg):
        p = k / n; y[k:k+seg] = bandnoise(seg, 200 + 2500*(1-p), 900 + 6000*(1-p))[: n-k]
    return y * np.sin(np.pi*tt/d)**1.5
def tick(f0=2400, n=int(0.06*SR)):
    tt = t(n); return np.sin(2*np.pi*f0*tt)*np.exp(-tt*90)
def chime(f0=587.33, d=2.6):           # soft bell: inharmonic partials
    n = int(d*SR); tt = t(n); y = np.zeros(n)
    for m, a, dec in ((1, 1, 1.6), (2.0, .35, 2.4), (2.76, .25, 3.2), (5.4, .08, 5)):
        y += a*np.sin(2*np.pi*f0*m*tt)*np.exp(-tt*dec)
    return y * np.minimum(1, tt/0.004)

# first third: a thump on each fast cut (the "push")
for at, g in ((3.22, .55), (4.08, .55), (4.94, .5), (5.94, .5)): put(thump(), at, g)
# into FS8: riser, then a deeper hit as the ring sweeps in
put(riser(0.85), 11.44 - 0.85, .16); put(thump(), 11.44, .6)
# word slot: a tick per discipline, then the 3-in-1 resolve
for at in (12.16, 13.12, 14.12): put(tick(2600), at, .16)
put(tick(1760), 15.0, .18); put(chime(880, 1.2), 15.0, .045)
# proof: hit on "harder than it looks"
put(thump(), 17.94, .5)
# the turn: air falls away into slow motion
put(whoosh_down(1.0), 24.88 - 0.35, .14)
# void 28.88-30.74: nothing but her voice
# resolve: chime as the neon appears, a fifth below to land it
put(chime(587.33), 32.62, .07, -.2); put(chime(392.0, 3.5), 33.36, .05, .2)

mix += fx
fade = int(0.6*SR); mix[-fade:] *= np.linspace(1, 0, fade)[:, None]
peak = np.abs(mix).max(); mix *= min(1, 0.89/peak)
subprocess.run(["ffmpeg","-v","error","-y","-f","f32le","-ar",str(SR),"-ac","2","-i","-","-c:a","pcm_s24le",sys.argv[2]], input=mix.astype(np.float32).tobytes(), check=True)
print("peak before limit", round(20*np.log10(peak), 1), "dB")
