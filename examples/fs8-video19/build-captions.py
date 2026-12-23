import json, html
W = json.load(open('transcript.json'))
toks = [(a, b, t.strip()) for a, b, t in W]
# cards: (line1, style1, line2, style2); words consumed by position; "3-in-1" eats 3 tokens
cards = [
 ("As an athlete,", "sans", None, None),
 ("I'm so used to thinking that", "sans", "getting stronger means", "serif"),
 ("pushing harder,", "sans", "lifting heavier", "serif"),
 ("and constantly challenging", "sans", "myself to do more.", "serif"),
 ("So when I heard about", "sans", "FS8,", "bold"),
 ("I was curious to see", "sans", None, None),
 ("how a low-impact workout", "sans", "would challenge me.", "serif"),
 ("FS8", "big", "combines Pilates,", "sans"),
 ("Strength Training", "sans", "and Mobility", "sans"),
 ("into one", "sans", "3-in-1 training experience.", "serif"),
 ("And let me tell you,", "sans", None, None),
 ("it's a lot harder than it looks!", "bold", None, None),
 ("The controlled movements,", "sans", "resistance and balance work", "sans"),
 ("challenged me", "sans", "in ways I wasn't expecting.", "serif"),
 ("It reminded me that", "sans", "strength isn't just about", "serif"),
 ("how hard you can push", "sans", "or how much you can lift.", "serif"),
 ("Sometimes it's about", "sans", None, None),
 ("control, stability", "bold", None, None),
 ("and knowing", "sans", "how to move well.", "serif"),
 ("And that's something I think", "sans", "every athlete can benefit from.", "serif"),
]
END = 40.9
# CTA VO, timed from transcript-cta.json placed at CTA_OFFSET (matches build-rev1.py)
CTA_OFFSET = 34.92
CW = [(a + CTA_OFFSET, t.strip()) for a, b, t in json.load(open('transcript-cta.json'))]
CTA = [("If you're looking to challenge yourself", "in a different way,"),
       ("find your local FS8 studio", "and give it a try!")]
LAST_VO_END = 35.17
i = 0
out = []
for c in cards:
    lines = []
    for txt, st in ((c[0], c[1]), (c[2], c[3])):
        if not txt: continue
        words = []
        for w in txt.split():
            n = 3 if w.startswith("3-in-1") else 2 if w == "low-impact" else 1
            words.append((w, toks[i][0])); i += n
        lines.append((st, words))
    out.append(lines)
assert i == len(toks), (i, len(toks))
starts = [max(0.1, l[0][1][0][1] - 0.08) for l in out]
j = 0
for a, b in CTA:
    lines = []
    for st, txt in (("sans", a), ("serif", b)):
        ws = []
        for w in txt.split(): ws.append((w, CW[j][0])); j += 1
        lines.append((st, ws))
    out.append(lines); starts.append(lines[0][1][0][1] - 0.08)
assert j == len(CW), (j, len(CW))
html_groups, js = [], []
for k, lines in enumerate(out):
    s = starts[k]; e = starts[k+1] - 0.02 if k+1 < len(out) else END
    if k == len(out) - len(CTA) - 1: e = LAST_VO_END
    gid = f"cap{k+1}"
    inner = []
    for li, (st, words) in enumerate(lines):
        spans = []
        lid = f"{gid}-l{li}"
        for wi, (w, t) in enumerate(words):
            wid = f"{lid}-w{wi}"
            spans.append(f'<span id="{wid}" class="w">{html.escape(w)}</span>')
            if st == "sans":
                js.append(f'  tl.set("#{wid}", {{opacity:1}}, {max(s, t - 0.02):.2f});')
        if st == "sans":
            inner.append(f'      <div id="{lid}" class="line {st}">{" ".join(spans)}</div>')
        else:
            t0 = max(s, words[0][1] - 0.04)
            inner.append(f'      <div id="{lid}" class="line {st} reveal">{" ".join(spans)}</div>')
            js.append(f'  tl.fromTo("#{lid}", {{opacity:0, filter:"blur(12px)", scaleX:1.4}}, {{opacity:1, filter:"blur(0px)", scaleX:1, duration:0.24, ease:"power3.out"}}, {t0:.2f});')
    html_groups.append(f'    <div id="{gid}" class="grp clip" data-start="{s:.2f}" data-duration="{e - s:.2f}" data-track-index="0">\n' + "\n".join(inner) + "\n    </div>")
    js.append(f'  tl.set("#{gid}", {{opacity:0}}, {e - 0.005:.3f});')
tpl = open('captions.tpl').read()
open('compositions/captions.html','w').write(
    tpl.replace("%GROUPS%", "\n".join(html_groups)).replace("%JS%", "\n".join(js)).replace("%DUR%", f"{END}"))
print("ok", len(out), "cards")
