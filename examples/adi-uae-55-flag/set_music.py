"""Drop any music file into the film: cut 10.9s, fade, master to -14 LUFS -> assets/music.m4a

Usage: python3 set_music.py path/to/track.mp3 [start_seconds] [length_seconds]
Without start_seconds it picks the loudest 10.9s window in the first 60s (skips quiet intros).
"""
import json, subprocess, sys

src = sys.argv[1]
LEN = float(sys.argv[3]) if len(sys.argv) > 3 else 10.9

def window_start():
    r = subprocess.run(["ffmpeg", "-hide_banner", "-t", "60", "-i", src, "-af",
                        "asetnsamples=4800,astats=metadata=1:reset=1,ametadata=print:key=lavfi.astats.Overall.RMS_level",
                        "-ac", "1", "-ar", "48000", "-f", "null", "-"], capture_output=True, text=True)
    lv = [float(l.split("=")[1]) for l in r.stderr.splitlines() if "RMS_level=" in l and "inf" not in l]
    step, n = 0.1, int(LEN / 0.1)
    if len(lv) <= n:
        return 0.0
    best = max(range(len(lv) - n), key=lambda i: sum(lv[i:i + n]))
    return round(best * step, 2)

start = float(sys.argv[2]) if len(sys.argv) > 2 else window_start()
pre = (f"atrim={start}:{start + LEN},asetpts=PTS-STARTPTS,afade=t=in:d=0.25,"
       f"afade=t=out:st={LEN - 1.7}:d=1.7")
r = subprocess.run(["ffmpeg", "-hide_banner", "-i", src, "-af", pre + ",loudnorm=I=-14:TP=-1.5:LRA=11:print_format=json",
                    "-f", "null", "-"], capture_output=True, text=True)
d = json.loads(r.stderr[r.stderr.rindex("{"):r.stderr.rindex("}") + 1])
ln = (f"loudnorm=I=-14:TP=-1.5:LRA=11:measured_I={d['input_i']}:measured_TP={d['input_tp']}:"
      f"measured_LRA={d['input_lra']}:measured_thresh={d['input_thresh']}:offset={d['target_offset']}:linear=true")
subprocess.run(["ffmpeg", "-v", "error", "-y", "-i", src, "-af", pre + "," + ln + ",aresample=48000",
                "-ac", "2", "-c:a", "aac", "-b:a", "256k", "assets/music.m4a"], check=True)
print(f"assets/music.m4a written from {src}, window {start}s to {start + LEN}s")
