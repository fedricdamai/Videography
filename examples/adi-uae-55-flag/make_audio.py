"""Rebuild assets/alhambra-10s.m4a: Tarrega, Recuerdos de la Alhambra (public domain composition).

Score: Mutopia Project, Orfeo Tracio Edition, CC BY-SA 3.0
  https://www.mutopiaproject.org/ftp/TarregaF/recuerdos/recuerdos.mid
Needs: fluidsynth, fluid-soundfont-gm, ffmpeg, pip mido.
Usage: python3 make_audio.py recuerdos.mid
"""
import random, subprocess, sys, json
import mido

src = sys.argv[1]
random.seed(55)
m = mido.MidiFile(src)
tr = m.tracks[1]

# 1. collect notes; drop LilyPond's CC7/CC11 volume ramps (they sink to silence)
t, other, open_, notes = 0, [], {}, []
for msg in tr:
    t += msg.time
    if msg.type == "note_on" and msg.velocity > 0:
        open_.setdefault(msg.note, []).append(t)
    elif msg.type == "note_off" or (msg.type == "note_on" and msg.velocity == 0):
        notes.append((open_[msg.note].pop(0), t, msg.note))
    elif msg.type == "control_change" and msg.control in (7, 11):
        continue
    else:
        other.append((t, msg))

# 2. humanize: firmer bass, softer tremolo with a lift on each group's first note, +-3 tick drift
notes.sort()
ev, last_on, grp = [], -999, 0
for on, off, n in notes:
    j = random.randint(-3, 3)
    if n < 57:
        v = random.randint(70, 78)
    else:
        grp = 0 if on - last_on > 200 else grp + 1
        last_on = on
        v = random.randint(60, 66) if grp % 3 == 0 else random.randint(46, 55)
    s = max(0, on + j)
    e = max(s + 4, off + j - 8)          # end early so a repeated pitch is never cut by the previous note-off
    ev.append((s, 1, mido.Message("note_on", note=n, velocity=v, channel=0)))
    ev.append((e, 0, mido.Message("note_off", note=n, velocity=0, channel=0)))
for tt, msg in other:
    ev.append((tt, -1, msg))
ev.append((0, -1, mido.Message("control_change", channel=0, control=7, value=100)))
ev.sort(key=lambda x: (x[0], x[1]))
out, prev = mido.MidiTrack(), 0
for tt, _, msg in ev:
    out.append(msg.copy(time=tt - prev))
    prev = tt
m.tracks[1] = out
m.save("human.mid")

# 3. render nylon guitar with room reverb, take 10.9s, master to -14 LUFS
subprocess.run(["fluidsynth", "-ni", "-g", "0.8", "-r", "48000",
                "-o", "synth.reverb.active=1", "-o", "synth.reverb.room-size=0.75", "-o", "synth.reverb.damp=0.35",
                "-o", "synth.reverb.width=0.9", "-o", "synth.reverb.level=0.55", "-o", "synth.chorus.active=0",
                "-F", "guitar.wav", "/usr/share/sounds/sf2/FluidR3_GM.sf2", "human.mid"], check=True, capture_output=True)
pre = ("atrim=0:10.9,asetpts=PTS-STARTPTS,highpass=f=70,equalizer=f=3200:t=q:w=1:g=1.5,"
       "afade=t=in:d=0.12,afade=t=out:st=9.2:d=1.7")
r = subprocess.run(["ffmpeg", "-hide_banner", "-i", "guitar.wav", "-af",
                    pre + ",loudnorm=I=-14:TP=-1.5:LRA=11:print_format=json", "-f", "null", "-"],
                   capture_output=True, text=True)
d = json.loads(r.stderr[r.stderr.rindex("{"):r.stderr.rindex("}") + 1])
ln = (f"loudnorm=I=-14:TP=-1.5:LRA=11:measured_I={d['input_i']}:measured_TP={d['input_tp']}:"
      f"measured_LRA={d['input_lra']}:measured_thresh={d['input_thresh']}:offset={d['target_offset']}:linear=true")
subprocess.run(["ffmpeg", "-v", "error", "-y", "-i", "guitar.wav", "-af", pre + "," + ln + ",aresample=48000",
                "-c:a", "aac", "-b:a", "256k", "assets/alhambra-10s.m4a"], check=True)
print("wrote assets/alhambra-10s.m4a")
