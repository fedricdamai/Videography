"""Cut Nika "Coming soon" trailers from the full Flow B draft.

Usage:
  python build_trailer.py DRAFT.mp4 COMING.mp4 OUT.mp4 [--cut teaser10|full] [--music music.mp3] [--sfx DIR]

DRAFT   the 43.4 s Flow B draft (1920x1080, 30 fps)
COMING  the "Coming soon." card rendered from coming-soon/index.html (2.44 s)

Cuts:
  teaser10 (default, 10.0 s)
    0.00-1.93  four lifestyle flashes, one beat each, the Nika toast on top
    1.93-3.53  "Life is busy."
    3.53-4.87  "...two buttons." and the Mirror / Inverse toggle flip
    4.87-7.30  "Coming soon." (word, line, flip to black); the music drop lands on the flip
    7.30-10.00 Nika logo, music rings out
  full (22.5 s): the longer cut with the streamer's call, her laugh and the "That's it." payoff.

Music: Mixkit "Motivating Mornings" (123 BPM, beat 0.4878 s, drop hit at 11.905 s).
Every cut is frame-exact at 30 fps and stays inside one shot of the draft.
"""
import argparse, os, subprocess

FPS = 30
BEAT = 0.4878
HERE = os.path.dirname(os.path.abspath(__file__))

# segments: (input, source start frame, length in frames, label)
# beds: (music start s, trailer start s, duration s, fade in s, fade out s)
# dialogue: (draft start frame, frames, trailer start label, gain)
# sfx: (file, trailer time expression relative to a label, gain)
CUTS = {
    "teaser10": {
        "segments": [
            ("draft", 15, 15, "surgeon"),
            ("draft", 72, 14, "pilot"),
            ("draft", 197, 15, "gym"),
            ("draft", 237, 14, "festival"),
            ("draft", 276, 48, "Life is busy."),
            ("draft", 342, 40, "two buttons + toggle"),
            ("coming", 0, 73, "Coming soon."),
            ("draft", 1125, 81, "Nika logo"),
        ],
        # one bed: starts on a beat so trailer 0.0 is on the grid; the drop (11.905 s) hits the black flip
        "beds": [(11.935 - 13 * BEAT, 0.0, None, 0.25, 1.2)],
        "dialogue": [],
        "sfx": [
            ("sfx-2364.mp3", "Life is busy.", 0.1, 0.5),
            ("sfx-1492.mp3", "two buttons + toggle", 0.8, 0.6),
            ("sfx-2364.mp3", "Coming soon.", BEAT, 0.5),
            ("sfx-2364.mp3", "Coming soon.", 2 * BEAT, 0.5),
            ("sfx-1485.mp3", "Coming soon.", 3 * BEAT, 0.9),
        ],
    },
    "full": {
        "segments": [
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
        ],
        "beds": [(2.179, 0.0, "until:streamer: listen to me, 50x long, right now", 0.4, 0.03),
                 (11.88, "at:That's it. movie night", None, 0.0, 1.5)],
        "dialogue": [(536, 87, "streamer: listen to me, 50x long, right now", 2.4),
                     (660, 34, "she laughs", 2.0)],
        "sfx": [
            ("sfx-2364.mp3", "Life is busy.", 0.3, 0.5),
            ("sfx-1492.mp3", "two buttons + toggle", 1.4, 0.6),
            ("sfx-2364.mp3", "Coming soon.", BEAT, 0.5),
            ("sfx-2364.mp3", "Coming soon.", 2 * BEAT, 0.5),
            ("sfx-1485.mp3", "Coming soon.", 3 * BEAT, 0.9),
        ],
    },
}


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument("draft"); ap.add_argument("coming"); ap.add_argument("out")
    ap.add_argument("--cut", default="teaser10", choices=sorted(CUTS))
    ap.add_argument("--music", default=os.path.join(HERE, "..", "flow-b", "assets", "music.mp3"))
    ap.add_argument("--sfx", default=os.path.join(HERE, "..", "flow-b", "assets"))
    a = ap.parse_args()
    cut = CUTS[a.cut]
    segs = cut["segments"]

    starts, t = [], 0
    for s in segs:
        starts.append(t); t += s[2]
    total = t / FPS
    at = {s[3]: f / FPS for s, f in zip(segs, starts)}

    def when(x):
        if isinstance(x, str) and x.startswith("at:"):
            return at[x[3:]]
        return x

    inputs = ["-i", a.draft, "-i", a.coming, "-i", a.music]
    idx = {"draft": 0, "coming": 1}
    fc, vl = [], []
    for i, (src, f0, n, _) in enumerate(segs):
        fc.append(f"[{idx[src]}:v]trim=start_frame={f0}:end_frame={f0 + n},setpts=PTS-STARTPTS,fps={FPS},format=yuv420p[v{i}]")
        vl.append(f"[v{i}]")
    fc.append("".join(vl) + f"concat=n={len(vl)}:v=1:a=0[vout]")

    labels = []
    for i, (ms, ts, dur, fin, fout) in enumerate(cut["beds"]):
        ts = when(ts)
        if isinstance(dur, str):
            dur = at[dur[6:]] - ts
        elif dur is None:
            dur = total - ts + 0.025
        if ts > 0:
            ts -= 0.025                     # tiny pre-roll so the transient sits on the cut
        chain = f"[2:a]atrim=start={ms}:duration={dur},asetpts=PTS-STARTPTS"
        if fin:
            chain += f",afade=t=in:d={fin}"
        chain += f",afade=t=out:st={max(0, dur - fout)}:d={fout},adelay={int(ts * 1000)}:all=1[b{i}]"
        fc.append(chain); labels.append(f"[b{i}]")
    for i, (f0, n, lab, gain) in enumerate(cut["dialogue"]):
        d = n / FPS
        fc.append(f"[0:a]atrim=start={f0 / FPS}:duration={d},asetpts=PTS-STARTPTS,afade=t=in:d=0.02,"
                  f"afade=t=out:st={d - 0.05}:d=0.05,volume={gain},adelay={int(at[lab] * 1000)}:all=1[d{i}]")
        labels.append(f"[d{i}]")
    for i, (fname, lab, off, gain) in enumerate(cut["sfx"]):
        inputs += ["-i", os.path.join(a.sfx, fname)]
        fc.append(f"[{3 + i}:a]adelay={int((at[lab] + off) * 1000)}:all=1,volume={gain}[s{i}]")
        labels.append(f"[s{i}]")
    fc.append("".join(labels) + f"amix=inputs={len(labels)}:normalize=0:duration=longest,"
              f"atrim=duration={total},loudnorm=I=-14:TP=-1:LRA=11,aresample=48000[aout]")

    cmd = ["ffmpeg", "-v", "error", "-y", *inputs, "-filter_complex", ";".join(fc),
           "-map", "[vout]", "-map", "[aout]", "-c:v", "libx264", "-crf", "16", "-preset", "medium",
           "-pix_fmt", "yuv420p", "-c:a", "aac", "-b:a", "256k", "-movflags", "+faststart", a.out]
    subprocess.run(cmd, check=True)
    for s, f in zip(segs, starts):
        print(f"{f / FPS:6.2f}-{(f + s[2]) / FPS:6.2f}  {s[3]}  (source {s[0]} {s[1] / FPS:.2f}s)")
    print(f"total {total:.2f}s -> {a.out}")


if __name__ == "__main__":
    main()
