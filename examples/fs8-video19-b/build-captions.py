"""Version B captions: phrase groups with word light-up, a word slot, and the void words.
Usage: python3 build-captions.py  (reads transcript.json, writes compositions/captions.html)"""
import json, html
T = [(round(a, 2), w.strip()) for a, b, w in json.load(open("transcript.json"))]
FIX = {36: "low-impact", 51: "3-in-1", 69: "controlled"}
SKIP = {37, 52, 53}
def words(i, j): return [(T[k][0], FIX.get(k, T[k][1])) for k in range(i, j+1) if k not in SKIP]
END = 35.6
# (token_from, token_to, kind)
G = [(0,2,"cap"),(3,11,"cap"),(12,15,"cap"),(16,22,"cap"),(23,28,"cap"),(29,41,"cap"),
     (42,48,"slot"),(49,55,"cap"),(56,60,"cap"),(61,67,"cap"),(68,74,"cap"),(75,81,"cap"),
     (82,89,"cap"),(90,100,"cap"),(101,111,"void"),(112,121,"cap")]
starts = [max(0.15, T[g[0]][0] - 0.12) for g in G]
H, J = [], []
def tw(sel, frm, to, at, dur, ease="power2.out"):
    J.append(f'  tl.fromTo("{sel}", {frm}, {{...{to}, duration:{dur}, ease:"{ease}"}}, {at:.2f});')
for gi, (a, b, kind) in enumerate(G):
    s = starts[gi]; e = (starts[gi+1] - 0.02) if gi+1 < len(G) else END
    gid = f"g{gi+1:02d}"
    if kind == "cap":
        ws = words(a, b)
        spans = " ".join(f'<span id="{gid}w{k}" class="w">{html.escape(w)}</span>' for k, (t, w) in enumerate(ws))
        H.append(f'    <div id="{gid}" class="clip grp" data-start="{s:.2f}" data-duration="{e-s:.2f}" data-track-index="0"><div class="in">{spans}</div></div>')
        tw(f"#{gid} .in", "{opacity:0, y:12}", "{opacity:1, y:0}", s, 0.28)
        for k, (t, w) in enumerate(ws): tw(f"#{gid}w{k}", "{opacity:0.38}", "{opacity:1}", max(s, t-0.03), 0.14)
        J.append(f'  tl.to("#{gid} .in", {{opacity:0, duration:0.16, ease:"power2.in"}}, {e-0.18:.2f});')
    elif kind == "slot":
        # "FS8 combines" small, then one big discipline at a time
        lead = words(42, 43)
        spans = " ".join(f'<span id="{gid}w{k}" class="w">{html.escape(w)}</span>' for k, (t, w) in enumerate(lead))
        items = [(T[44][0], "Pilates."), (T[45][0], "Strength<br>training."), (T[48][0], "Mobility.")]
        slot = "".join(f'<div id="{gid}s{k}" class="sw">{w}</div>' for k, (t, w) in enumerate(items))
        H.append(f'    <div id="{gid}" class="clip grp hi" data-start="{s:.2f}" data-duration="{e-s:.2f}" data-track-index="0"><div class="in">{spans}</div><div class="slot">{slot}</div></div>')
        tw(f"#{gid} .in", "{opacity:0, y:12}", "{opacity:1, y:0}", s, 0.28)
        for k, (t, w) in enumerate(lead): tw(f"#{gid}w{k}", "{opacity:0.38}", "{opacity:1}", max(s, t-0.03), 0.14)
        for k, (t, w) in enumerate(items):
            tw(f"#{gid}s{k}", '{opacity:0, yPercent:45, filter:"blur(8px)"}', '{opacity:1, yPercent:0, filter:"blur(0px)"}', t-0.04, 0.34, "power3.out")
            out = items[k+1][0]-0.06 if k+1 < len(items) else e-0.2
            J.append(f'  tl.to("#{gid}s{k}", {{opacity:0, yPercent:-35, filter:"blur(6px)", duration:0.2, ease:"power2.in"}}, {out-0.2:.2f});')
        J.append(f'  tl.to("#{gid} .in", {{opacity:0, duration:0.16, ease:"power2.in"}}, {e-0.18:.2f});')
    else:  # void: small lead line, then Control. / Stability. settle in, big
        lead = words(101, 103)
        spans = " ".join(f'<span id="{gid}w{k}" class="w">{html.escape(w)}</span>' for k, (t, w) in enumerate(lead))
        lead2 = words(106, 111)
        spans2 = " ".join(f'<span id="{gid}x{k}" class="w">{html.escape(w)}</span>' for k, (t, w) in enumerate(lead2))
        H.append(f'    <div id="{gid}" class="clip grp" data-start="{s:.2f}" data-duration="{e-s:.2f}" data-track-index="0"><div id="{gid}a" class="in">{spans}</div><div id="{gid}b" class="in">{spans2}</div><div class="void"><div id="{gid}v0" class="vw">Control.</div><div id="{gid}v1" class="vw">Stability.</div></div></div>')
        tw(f"#{gid}a", "{opacity:0, y:12}", "{opacity:1, y:0}", s, 0.28)
        for k, (t, w) in enumerate(lead): tw(f"#{gid}w{k}", "{opacity:0.38}", "{opacity:1}", max(s, t-0.03), 0.14)
        for k, tok in enumerate((104, 105)):
            tw(f"#{gid}v{k}", '{opacity:0, scale:1.06, filter:"blur(12px)"}', '{opacity:1, scale:1, filter:"blur(0px)"}', T[tok][0]-0.06, 0.6, "power2.out")
        sw = T[106][0] - 0.12
        J.append(f'  tl.to("#{gid}a", {{opacity:0, duration:0.14, ease:"power2.in"}}, {sw-0.14:.2f});')
        tw(f"#{gid}b", "{opacity:0, y:12}", "{opacity:1, y:0}", sw, 0.28)
        for k, (t, w) in enumerate(lead2): tw(f"#{gid}x{k}", "{opacity:0.38}", "{opacity:1}", max(sw, t-0.03), 0.14)
        J.append(f'  tl.to("#{gid}b, #{gid} .void", {{opacity:0, duration:0.22, ease:"power2.in"}}, {e-0.24:.2f});')
tpl = open("captions.tpl").read()
open("compositions/captions.html", "w").write(tpl.replace("%GROUPS%", "\n".join(H)).replace("%JS%", "\n".join(J)))
print(len(G), "groups")
