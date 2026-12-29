"""Mix the chop track from assets/schedule.js.

One chop per knife hit, peak landing one frame after the picture. Three takes
carved from one CC0 recording ("Crispy Spring Onion" by PureAudioNinja,
freesound.org/s/339050), rotated so no two neighbours repeat.

    python3 build.py      # writes assets/chops.wav, then syncs the 16:9 project

The square project is the source. The 16:9 project (../adi-slice-16x9) gets
copies of the schedule, the drawing engine and the chop track, so edit them here.
"""
import json
import subprocess
from pathlib import Path

import numpy as np

HERE = Path(__file__).parent
SR = 48000
SRC = HERE / ".media/audio/sfx/sfx_002.mp3"
OUT = HERE / "assets/chops.wav"
FRAME = 1 / 60

sched = json.loads(subprocess.run(
    ["node", "-e", "const vm=require('vm'),fs=require('fs');const c={window:{}};"
     "vm.runInNewContext(fs.readFileSync(process.argv[1],'utf8'),c);"
     "process.stdout.write(JSON.stringify(c.window.ADI_SCHEDULE))", str(HERE / "assets/schedule.js")],
    capture_output=True, text=True, check=True).stdout)

raw = np.frombuffer(subprocess.run(
    ["ffmpeg", "-v", "error", "-i", str(SRC), "-ac", "1", "-ar", str(SR), "-f", "s16le", "-"],
    capture_output=True, check=True).stdout, np.int16) / 32768.0

# (peak time in the source, seconds of lead-in kept for slow cuts)
PEAKS = [0.255, 0.945, 1.475]


def take(i, lead, tail):
    p = PEAKS[i]
    a, b = int((p - lead) * SR), int((p + tail) * SR)
    x = raw[a:b].copy()
    fi = int(0.004 * SR)
    x[:fi] *= np.linspace(0, 1, fi)
    fo = int(0.08 * SR)
    x[-fo:] *= np.linspace(1, 0, fo) ** 2
    return x, int(lead * SR)


mix = np.zeros(int(sched["duration"] * SR) + SR)
rng = np.random.default_rng(3)
for n, h in enumerate(sched["hits"]):
    single = h["strength"] >= 1
    x, lead = take(n % 3, 0.05 if single else 0.03, 0.40 if single else 0.24)
    gain = (1.0 if single else 0.62) * rng.uniform(0.85, 1.0)
    at = int((h["t"] + FRAME) * SR) - lead
    mix[at:at + len(x)] += x * gain

peak = np.abs(mix).max()
mix *= 10 ** (-3 / 20) / peak
tmp = HERE / ".media/chops_raw.wav"
pcm = (np.clip(mix, -1, 1) * 32767).astype(np.int16)
import wave
with wave.open(str(tmp), "wb") as w:
    w.setnchannels(1); w.setsampwidth(2); w.setframerate(SR); w.writeframes(pcm.tobytes())

# lift the chops toward social loudness, true peak held at -1 dBTP
subprocess.run(["ffmpeg", "-v", "error", "-y", "-i", str(tmp), "-af",
                "volume=14dB,alimiter=limit=0.84:attack=1:release=40:level=false,aresample=48000",
                "-ac", "2", str(OUT)], check=True)
print("wrote", OUT, len(sched["hits"]), "hits")

# keep the 16:9 project in step: same cuts, same engine, same sound
import shutil
WIDE = HERE.parent / "adi-slice-16x9" / "assets"
if WIDE.parent.exists():
    WIDE.mkdir(exist_ok=True)
    for name in ["schedule.js", "slice-engine.js", "chops.wav"]:
        shutil.copy2(HERE / "assets" / name, WIDE / name)
    print("synced", WIDE)
