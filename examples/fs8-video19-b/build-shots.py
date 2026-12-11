"""Version B picture edit. Each shot: (id, source, src_in, timeline_start, timeline_end, speed, zoom_from, zoom_to).
Timeline times are cut on the VO. Speed < 1 = interpolated slow motion. Zoom = punch-in over the shot.
Usage: python3 build-shots.py <raw clips dir> <work dir> <out.mp4>"""
import subprocess, sys, os
RAW, WORK, OUT = sys.argv[1], sys.argv[2], sys.argv[3]
os.makedirs(WORK, exist_ok=True)
SHOTS = [
 # first third: the athlete's belief. fast, on the verbs, punch-ins
 ("s01", "i02", 0.50,  0.00,  1.06, 1.0, 1.00, 1.06),  # As an athlete,
 ("s02", "i03", 1.44,  1.06,  3.22, 1.0, 1.00, 1.08),  # ...getting stronger (flex lands on "stronger")
 ("s03", "w03", 1.00,  3.22,  4.08, 1.0, 1.08, 1.16),  # pushing harder,
 ("s04", "w14", 5.80,  4.08,  4.94, 1.0, 1.08, 1.16),  # lifting heavier
 ("s05", "w15", 1.00,  4.94,  5.94, 1.0, 1.06, 1.14),  # and constantly challenging
 ("s06", "w04", 3.00,  5.94,  7.04, 1.0, 1.06, 1.14),  # myself to do more.
 # discovery: walking into FS8
 ("s07", "i01", 0.00,  7.04,  8.46, 1.0, 1.00, 1.04),  # So when I heard about FS8,
 ("s08", "i01", 2.30,  8.46,  9.74, 1.0, 1.04, 1.08),  # I was curious to see how a low impact
 ("s09", "w19", 0.50,  9.74, 11.44, 1.0, 1.00, 1.05),  # workout would challenge me.
 # how it works: the ring, then one shot per discipline (word slot)
 ("s10", "w13", 5.00, 11.44, 12.16, 1.0, 1.00, 1.03),  # FS8 combines
 ("s11", "w16", 2.00, 12.16, 13.12, 1.0, 1.04, 1.08),  # Pilates,
 ("s12", "w14", 1.00, 13.12, 14.12, 1.0, 1.04, 1.08),  # Strength Training
 ("s13", "w07", 5.50, 14.12, 15.00, 1.0, 1.04, 1.08),  # and Mobility
 ("s14", "w01", 8.00, 15.00, 16.96, 1.0, 1.00, 1.06),  # into one 3-in-1 training experience.
 # proof
 ("s15", "w12", 7.00, 16.96, 17.94, 1.0, 1.00, 1.04),  # And let me tell you,
 ("s16", "w08", 1.50, 17.94, 19.94, 1.0, 1.04, 1.16),  # it's a lot harder than it looks.
 ("s17", "w17", 1.00, 19.94, 21.20, 1.0, 1.00, 1.05),  # The controlled movements,
 ("s18", "w06", 0.50, 21.20, 21.96, 1.0, 1.00, 1.04),  # resistance
 ("s19", "w21", 1.00, 21.96, 22.48, 1.0, 1.00, 1.03),  # and balance work
 ("s20", "w09", 3.00, 22.48, 24.88, 1.0, 1.00, 1.08),  # challenged me in ways I wasn't expecting.
 # the turn: slow motion, slower cutting
 ("s21", "w15", 0.30, 24.88, 26.84, 0.6, 1.10, 1.02),  # It reminded me that strength isn't just about
 ("s22", "w01", 19.0, 26.84, 28.88, 0.6, 1.00, 1.06),  # how hard you can push or how much you can lift.
 ("s23", "w16", 6.00, 28.88, 30.74, 0.6, 1.00, 1.00),  # Sometimes it's about control,   (void: held, no zoom)
 ("s24", "w13", 6.00, 30.74, 32.62, 0.6, 1.00, 1.04),  # stability and knowing how to move well.
 ("s25", "ending", 4.05, 32.62, 37.60, 0.78, 1.00, 1.05), # And that's something... + end hold under the neon
]
parts = []
for sid, src, a, t0, t1, speed, z0, z1 in SHOTS:
    dur = t1 - t0; n = round(dur * 30); srcdur = dur * speed + 0.2
    f = f"{RAW}/{src}.vid" if src != "ending" else f"{RAW}/ending.mp4"
    out = f"{WORK}/{sid}.mp4"
    vf = []
    if src == "i03": vf.append("scale=1728:3072:flags=lanczos")  # 1080x1920 portrait source
    else: vf.append("scale=1728:3072:flags=lanczos")
    vf.append("fps=30")
    if speed != 1.0:
        vf += [f"setpts=PTS/{speed}", "minterpolate=fps=30:mi_mode=mci:mc_mode=aobmc:vsbmc=1"]
    zexpr = f"{z0}+({z1}-{z0})*on/{max(n-1,1)}"
    vf.append(f"zoompan=z='{zexpr}':x='iw/2-(iw/zoom/2)':y='ih/2-(ih/zoom/2)':d=1:s=1080x1920:fps=30")
    vf.append("format=yuv420p,setsar=1")
    cmd = ["ffmpeg","-v","error","-y","-ss",f"{a}","-t",f"{srcdur:.3f}","-i",f,"-map","0:v:0","-an","-vf",",".join(vf),
           "-frames:v",str(n),"-c:v","libx264","-crf","14","-preset","medium",out]
    subprocess.run(cmd, check=True); parts.append(out); print(sid, n, "frames")
with open(f"{WORK}/list.txt","w") as fh:
    for p in parts: fh.write(f"file '{p}'\n")
subprocess.run(["ffmpeg","-v","error","-y","-f","concat","-safe","0","-i",f"{WORK}/list.txt","-c","copy",OUT], check=True)
print("done", OUT)
