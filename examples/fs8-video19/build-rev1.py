"""Revision 1 of video 19, built on the client-approved cut (your "Video 19 Revision 1" export).

Changes:
 1. Mirror selfie (0.97-3.27) replaced by the studio flex (w10), flex on "stronger".
    The mirror has PILATES-TONE-YOGA / TANJONG RHU right beside her head, so a crop could not hide it.
 2. The hallway shot now starts as she takes the door handle (FS8 / PILATES-TONE-YOGA wall sign gone),
    pushed in 1.45x toward the right so the TONE YOGA lettering and address decal on the glass drop out.
    "pushing harder, lifting heavier" (3.27-4.87) is covered by the back-muscle close-up (w15).
 3. CTA VO ("If you're looking to challenge yourself...") after the last line; the sofa ending
    (4.30-8.20, she looks at camera throughout) runs at 0.42x to 40.9s under it.
Audio: the revision's own mix (your SFX edits) untouched to 35.2s, then a tuing on the CTA and
typewriter keys on "find your local FS8 studio" (samples from the first draft's SFX stem).

Usage: python3 build-rev1.py <rev1.mp4> <raw_dir> <draft_no_vocals.wav> <work_dir> <cta_vo.mp4>
Writes assets/footage-rev1.mp4 (1080x1920, 30fps, picture + audio).
"""
import subprocess, sys, os, numpy as np
REV, RAW, STEM, WORK, CTA_VO = sys.argv[1:6]
CLEAN = "assets/footage-newvo-clean.mp4"   # version A picture, no captions
END = 40.9
CTA_OFFSET = 34.92        # CTA VO file time 0 on the timeline; speech starts at file 0.43 -> 35.35
CTA_GAIN_DB = 1.5         # CTA VO is -18.5 LUFS, main VO -17.0
os.makedirs(WORK, exist_ok=True)
SCALE = "scale=1080:1920:flags=lanczos,setsar=1,fps=30,format=yuv420p"

def ff(*a): subprocess.run(["ffmpeg", "-v", "error", "-y", *a], check=True)
def enc(out): return ["-an", "-c:v", "libx264", "-crf", "14", "-preset", "slow", out]
fr = lambda f: f / 30

# (name, src, in, out_frames, extra filter)
segs = []
def seg(name, src, ss, f0, f1, vf=""):
    out = f"{WORK}/{name}.mp4"
    chain = (vf + "," if vf else "") + SCALE
    ff("-ss", f"{ss:.4f}", "-i", src, "-frames:v", str(f1 - f0), "-vf", chain, *enc(out))
    segs.append(out)

seg("p1_selfie", CLEAN, 0.0, 0, 29)                                     # 0.00-0.97 as before
seg("p2_flex",   f"{RAW}/w10.vid", 2.37, 29, 98)                         # 0.97-3.27 flex peaks on "stronger"
seg("p3_back",   f"{RAW}/w15.vid", 1.40, 98, 146)                        # 3.27-4.87 pushing harder, lifting heavier
seg("p4_door",   f"{RAW}/i01.vid", 2.337, 146, 207,                      # 4.87-6.90 hand on the door
    "crop=1190:2116:518:478")
seg("p5_main",   CLEAN, fr(207), 207, 947)                               # 6.90-31.57 as before
# 31.57-39.60: sofa 4.30-7.90 slowed to fill (motion-interpolated)
n_end = round(END * 30) - 947
slow = n_end / 30 / 3.9
seg("p6_sofa", f"{RAW}/ending.mp4", 4.30, 0, n_end,
    f"trim=duration=3.9,setpts=PTS*{slow:.5f},minterpolate=fps=30:mi_mode=mci:mc_mode=aobmc:vsbmc=1")

lst = f"{WORK}/list.txt"
open(lst, "w").write("".join(f"file '{os.path.abspath(s)}'\n" for s in segs))
pic = f"{WORK}/picture.mp4"
ff("-f", "concat", "-safe", "0", "-i", lst, "-c", "copy", pic)

# ---- audio
SR = 48000
def pcm(path):
    b = subprocess.run(["ffmpeg", "-v", "error", "-i", path, "-ac", "2", "-ar", str(SR), "-f", "f32le", "-"],
                       capture_output=True, check=True).stdout
    return np.frombuffer(b, np.float32).reshape(-1, 2).copy()
mix = np.zeros((int(END * SR), 2), np.float32)
rev = pcm(REV)[: int(35.2 * SR)]
rev[-int(0.05 * SR):] *= np.linspace(1, 0, int(0.05 * SR))[:, None]
mix[: len(rev)] += rev
stem = pcm(STEM)
def cut(a, b):
    x = stem[int(a * SR):int(b * SR)].copy()
    i, o = int(0.002 * SR), int(0.015 * SR)
    x[:i] *= np.linspace(0, 1, i)[:, None]; x[-o:] *= np.linspace(1, 0, o)[:, None]
    return x
TUING = cut(6.05, 6.90)
KEYS = [cut(t - 0.005, t + 0.075) for t in (19.005, 19.145, 19.229, 19.304, 19.464, 19.554)]
def put(x, t, g=1.0):
    i = int(t * SR); n = min(len(x), len(mix) - i); mix[i:i + n] += x[:n] * g
cta = pcm(CTA_VO) * 10 ** (CTA_GAIN_DB / 20)
i0 = int(CTA_OFFSET * SR); mix[i0:i0 + len(cta)] += cta[: len(mix) - i0]
import json
CW = json.load(open("transcript-cta.json"))
CTA1 = CTA_OFFSET + CW[0][0] - 0.08                        # card 1 in (matches build-captions.py)
CTA2 = CTA_OFFSET + CW[10][0]                              # "find"
put(TUING, CTA1 - 0.01)
for k in range(5):                 # find your local FS8 studio, one key per spoken word
    put(KEYS[k], CTA_OFFSET + CW[10 + k][0] - 0.02, 0.9)
fade = int(0.4 * SR); mix[-fade:] *= np.linspace(1, 0, fade)[:, None]
peak = np.abs(mix).max()
if peak > 0.97: mix *= 0.97 / peak
wav = f"{WORK}/sound.wav"
subprocess.run(["ffmpeg", "-v", "error", "-y", "-f", "f32le", "-ar", str(SR), "-ac", "2", "-i", "-", wav],
               input=mix.tobytes(), check=True)
ff("-i", pic, "-i", wav, "-map", "0:v", "-map", "1:a", "-c:v", "copy", "-c:a", "aac", "-b:a", "256k",
   "-t", f"{END}", "assets/footage-rev1.mp4")
print("ok", END, "s; picture frames", 947 + n_end)
