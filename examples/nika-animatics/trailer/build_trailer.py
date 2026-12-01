"""Cut the Nika "Coming soon" trailer (22.5 s) from the full Flow B draft.

Usage:
  python build_trailer.py DRAFT.mp4 COMING.mp4 OUT.mp4 [--music music.mp3] [--sfx DIR]

DRAFT   the 43.4 s Flow B draft (1920x1080, 30 fps)
COMING  the "Coming soon." card rendered from coming-soon/index.html (2.44 s)

Edit logic (trailer seconds):
  0.00-5.87   six lifestyle shots, 2 beats each, the Nika toast rising across them
  5.87-7.67   "Life is busy."  (the draft's card, untouched)
  7.67-9.60   "So we made copy trading into two buttons." + the Mirror / Inverse toggle
  9.60-13.63  music cuts out: the streamer's call, then her laugh (draft audio)
  13.63-16.57 the drop lands: "That's it." on movie night, gaming, dinner
  16.57-19.00 "Coming soon." (same move as "Life is busy.": word, line, flip to black)
  19.00-22.50 Nika logo, music rings out
Music: Mixkit "Motivating Mornings" (123 BPM). Bed A is the quiet build, cut just before the
drop; bed B starts on the drop hit (11.905 s in the track) at the payoff cut.
Every cut is frame-exact at 30 fps and stays inside one shot of the draft.
"""
import argparse, os, subprocess

FPS = 30
HERE = os.path.dirname(os.path.abspath(__file__))
# (input, source start frame, length in frames, label)
SEGMENTS = [
    ("draft", 15, 29, "surgeon"),
    ("draft", 72, 30, "pilot"),
    ("draft", 119, 29, "parent and child"),
    ("draft", 156, 29, "runner"),
    ("draft", 197, 29, "gym"),
    ("draft", 237, 30, "festival"),
    ("draft", 270, 54, "Life is busy."),
    ("draft", 324, 58, "two buttons + toggle"),
    ("draft", 536, 87, "streamer: listen to me, 50x long, right now"),
    ("draft", 660, 34, "she laughs"),
    ("draft", 780, 30, "That's it. movie night"),
    ("draft", 812, 29, "That's it. gaming"),
    ("draft", 858, 29, "That's it. dinner"),
    ("coming", 0, 73, "Coming soon."),
    ("draft", 1125, 105, "Nika logo"),
]


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument("draft"); ap.add_argument("coming"); ap.add_argument("out")
    ap.add_argument("--music", default=os.path.join(HERE, "..", "flow-b", "assets", "music.mp3"))
    ap.add_argument("--sfx", default=os.path.join(HERE, "..", "flow-b", "assets"))
    a = ap.parse_args()

    starts, t = [], 0
    for s in SEGMENTS:
        starts.append(t); t += s[2]
    total = t / FPS
    at = {s[3]: f / FPS for s, f in zip(SEGMENTS, starts)}

    inputs = ["-i", a.draft, "-i", a.coming, "-i", a.music,
              "-i", f"{a.sfx}/sfx-2364.mp3", "-i", f"{a.sfx}/sfx-1492.mp3", "-i", f"{a.sfx}/sfx-1485.mp3"]
    idx = {"draft": 0, "coming": 1}
    fc, vl = [], []
    for i, (src, f0, n, _) in enumerate(SEGMENTS):
        fc.append(f"[{idx[src]}:v]trim=start_frame={f0}:end_frame={f0 + n},setpts=PTS-STARTPTS,fps={FPS},format=yuv420p[v{i}]")
        vl.append(f"[v{i}]")
    fc.append("".join(vl) + f"concat=n={len(vl)}:v=1:a=0[vout]")

    # Audio
    tD, tL, tP = at["streamer: listen to me, 50x long, right now"], at["she laughs"], at["That's it. movie night"]
    tC = at["Coming soon."]
    bedA_start = 2.179                      # a beat, so trailer 0.0 is on the grid; ends before the drop
    aud = [
        f"[2:a]atrim=start={bedA_start}:duration={tD},asetpts=PTS-STARTPTS,afade=t=in:d=0.4,afade=t=out:st={tD - 0.03}:d=0.03,volume=1.15[bA]",
        f"[0:a]atrim=start={536 / FPS}:duration={87 / FPS},asetpts=PTS-STARTPTS,afade=t=in:d=0.02,afade=t=out:st={87 / FPS - 0.04}:d=0.04,volume=2.4,adelay={int(tD * 1000)}:all=1[d1]",
        f"[0:a]atrim=start={660 / FPS}:duration={34 / FPS},asetpts=PTS-STARTPTS,afade=t=in:d=0.02,afade=t=out:st={34 / FPS - 0.06}:d=0.06,volume=2.0,adelay={int(tL * 1000)}:all=1[d2]",
        f"[2:a]atrim=start=11.88:duration={total - tP + 0.025},asetpts=PTS-STARTPTS,afade=t=out:st={total - tP - 1.5}:d=1.5,adelay={int((tP - 0.025) * 1000)}:all=1,volume=1.0[bB]",
        f"[3:a]asplit=3[k1][k2][k3]",
        f"[k1]adelay={int((at['Life is busy.'] + 0.3) * 1000)}:all=1,volume=0.5[s1]",
        f"[k2]adelay={int((tC + 0.488) * 1000)}:all=1,volume=0.5[s2]",
        f"[k3]adelay={int((tC + 0.976) * 1000)}:all=1,volume=0.5[s3]",
        f"[4:a]adelay={int((at['two buttons + toggle'] + 1.4) * 1000)}:all=1,volume=0.6[s4]",
        f"[5:a]adelay={int((tC + 1.463) * 1000)}:all=1,volume=0.9[s5]",
        "[bA][d1][d2][bB][s1][s2][s3][s4][s5]amix=inputs=9:normalize=0:duration=longest,"
        f"atrim=duration={total},loudnorm=I=-14:TP=-1:LRA=11,aresample=48000[aout]",
    ]
    fc += aud
    cmd = ["ffmpeg", "-v", "error", "-y", *inputs, "-filter_complex", ";".join(fc),
           "-map", "[vout]", "-map", "[aout]", "-c:v", "libx264", "-crf", "16", "-preset", "medium",
           "-pix_fmt", "yuv420p", "-c:a", "aac", "-b:a", "256k", "-movflags", "+faststart", a.out]
    subprocess.run(cmd, check=True)
    for s, f in zip(SEGMENTS, starts):
        print(f"{f / FPS:6.2f}-{(f + s[2]) / FPS:6.2f}  {s[3]}  (source {s[0]} {s[1] / FPS:.2f}s)")
    print(f"total {total:.2f}s -> {a.out}")


if __name__ == "__main__":
    main()
