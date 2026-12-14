"""Builds the gift-tag plate: Mixkit 4887 (4K) with the sticky note's pencil writing
("DEAR MOM!") replaced by a pencilled MERRY CHRISTMAS! signed with the ADI symbol.

On brand: the red wrapping paper and the red props turn ADI burgundy (#3E000D), and the
blue sticky note turns Electric Orange (#FF710A), a colour neon sticky notes really come in.
Both keep the footage's own light and texture: only colour moves, shading stays.

How it stays real:
- The note is found every frame by its colour (light blue, unlike anything else in the shot).
- The old writing is erased by a grayscale closing inside the note, which lifts thin dark
  strokes and keeps the paper's own shading.
- The new writing rides on the note's measured centre and angle, is multiplied in like
  graphite, and only lands on blue pixels, so the fingers that press the note stay on top.
- It is motion-blurred by the note's own speed while the hand places it.

Run from the project folder:
    ../../.venv/bin/python -I tools/tag_plate.py .src/4887.mp4 assets/footage/gift.mp4 [--preview]
"""

import sys, subprocess, math
import numpy as np, cv2
from PIL import Image, ImageDraw, ImageFont

SRC, OUT = (sys.argv + ["", ""])[1:3]
PREVIEW = "--preview" in sys.argv
FPS = 24000 / 1001
ROI = (2200, 600)          # x, y of the search window (the gift side of the frame)
WRITE_FROM = 150           # first frame the note is flat enough for a rigid pose
CURL_FROM = 143            # first frame the whole note is in view; until WRITE_FROM it rides a 4-corner warp
NOTE = 366                 # note side in source px, measured at rest
FONT = ".src/ReenieBeanie.ttf"
SYMBOL = ".src/symbol.png"  # official ADI symbol, rasterised from assets/logo/adi-white-mono.svg

def find_note(f):
    x0, y0 = ROI
    hsv = cv2.cvtColor(f[y0:, x0:], cv2.COLOR_BGR2HSV)
    m = cv2.inRange(hsv, (92, 70, 90), (112, 255, 255))
    m = cv2.morphologyEx(m, cv2.MORPH_OPEN, np.ones((7, 7), np.uint8))
    n, lab, st, _ = cv2.connectedComponentsWithStats(m)
    if n < 2:
        return None, None
    k = 1 + int(np.argmax(st[1:, cv2.CC_STAT_AREA]))
    if st[k, cv2.CC_STAT_AREA] < 20000:
        return None, None
    mk = np.zeros(f.shape[:2], np.uint8)
    mk[y0:, x0:] = (lab == k).astype(np.uint8) * 255
    mk = cv2.morphologyEx(mk, cv2.MORPH_CLOSE, np.ones((15, 15), np.uint8))
    cs, _ = cv2.findContours(mk, cv2.RETR_EXTERNAL, cv2.CHAIN_APPROX_SIMPLE)
    c = max(cs, key=cv2.contourArea)
    return mk, cv2.minAreaRect(c)


def lab_of(hexc):
    bgr = np.array([[[int(hexc[i:i + 2], 16) / 255 for i in (4, 2, 0)]]], np.float32)
    return cv2.cvtColor(bgr, cv2.COLOR_BGR2LAB)[0, 0]


BURGUNDY, ORANGE = lab_of("3E000D"), lab_of("FF710A")
RED_L, RED_B = 0.42, -15   # tuned so the graded wrap lands on the brand burgundy's hue


def soft(x, a, b):
    return np.clip((x - a) / (b - a), 0, 1)


def recolour(f, note_mk):
    """Reds to burgundy, the note's blue to orange. Lightness keeps the paper's creases and the light."""
    hsv = cv2.cvtColor(f, cv2.COLOR_BGR2HSV).astype(np.float32)
    h, sat, val = hsv[..., 0], hsv[..., 1], hsv[..., 2]
    # Red: hue near 176 (wraps at 180), saturated well past skin (S 25-50 here).
    dh = np.minimum(np.abs(h - 176), 180 - np.abs(h - 176))
    w_red = (1 - soft(dh, 9, 14)) * soft(sat, 62, 95) * soft(val, 30, 60)
    w_red = cv2.GaussianBlur(w_red, (0, 0), 1.5)
    # Blue note: hue near 104 inside the (grown) note, so the blue fairy lights stay blue.
    w_note = np.zeros_like(w_red)
    if note_mk is not None:
        grown = cv2.GaussianBlur(cv2.dilate(note_mk, np.ones((25, 25), np.uint8)), (0, 0), 4).astype(np.float32) / 255
        w_note = (1 - soft(np.abs(h - 104), 14, 26)) * soft(sat, 22, 55) * grown
        # The note's own edge pixels mix with the wrap behind them: take them whole.
        edge = cv2.GaussianBlur(cv2.dilate(note_mk, np.ones((5, 5), np.uint8)), (0, 0), 1.5).astype(np.float32) / 255
        w_note = np.maximum(w_note, edge)
        w_red = w_red * (1 - w_note)
    if w_red.max() < 0.01 and w_note.max() < 0.01:
        return f
    lab = cv2.cvtColor(f.astype(np.float32) / 255, cv2.COLOR_BGR2LAB)
    L = lab[..., 0]
    # Burgundy paper: darker, a touch more chroma, hue turned toward the brand burgundy.
    red = np.empty_like(lab)
    red[..., 0] = L * RED_L
    k = np.clip(L / 40, 0.3, 1.4)[..., None]
    red[..., 1] = BURGUNDY[1] * 1.15 * k[..., 0]
    red[..., 2] = RED_B * k[..., 0]   # below zero on purpose: the warm grade adds yellow back
    # Orange note: a little brighter than the blue, with the brand orange's chroma scaled by the light.
    org = np.empty_like(lab)
    org[..., 0] = np.clip(L * 1.12, 0, 96)
    k = np.clip(L / 58, 0.25, 1.2)[..., None]
    org[..., 1:] = ORANGE[1:] * 0.9 * k
    out = lab * (1 - w_red[..., None] - w_note[..., None]) + red * w_red[..., None] + org * w_note[..., None]
    return (cv2.cvtColor(out, cv2.COLOR_LAB2BGR) * 255).clip(0, 255).astype(np.uint8)


def note_quad(mk):
    """The note's four corners while it is still curled: its hull simplified to a quadrilateral."""
    ys, xs = np.nonzero(mk)
    if len(xs) == 0 or ys.max() >= 2155 or xs.max() >= 3835:
        return None
    cs, _ = cv2.findContours(mk, cv2.RETR_EXTERNAL, cv2.CHAIN_APPROX_SIMPLE)
    hull = cv2.convexHull(max(cs, key=cv2.contourArea))
    per = cv2.arcLength(hull, True)
    for e in np.linspace(0.01, 0.12, 40):
        q = cv2.approxPolyDP(hull, e * per, True)
        if len(q) == 4:
            return q.reshape(4, 2).astype(np.float32)
    return None


def writing_layer():
    """Note-local alpha (NOTE x NOTE at 2x): pencil caps like the original, plus the ADI symbol."""
    S = NOTE * 2
    img = Image.new("L", (S, S), 0)
    d = ImageDraw.Draw(img)
    f1 = ImageFont.truetype(FONT, 230)
    f2 = ImageFont.truetype(FONT, 150)
    # Lines drift a little, as a hand writes.
    d.text((70, 40), "MERRY", font=f1, fill=255)
    d.text((40, 250), "CHRISTMAS!", font=f2, fill=255)
    d.text((205, 478), "- ADI", font=f2, fill=255)
    a = np.array(img).astype(np.float32) / 255
    sym = Image.open(SYMBOL).split()[-1]
    sw = 112
    sym = sym.resize((sw, round(sym.height * sw / sym.width)), Image.LANCZOS)
    s = np.array(sym).astype(np.float32) / 255
    # Pencil shading: the symbol filled with hatching, its edge drawn harder.
    yy, xx = np.mgrid[: s.shape[0], : s.shape[1]]
    hatch = (np.sin((xx + yy) * 0.75) > 0.1).astype(np.float32) * 0.5
    edge = cv2.morphologyEx((s > 0.5).astype(np.uint8), cv2.MORPH_GRADIENT, np.ones((5, 5), np.uint8)).astype(np.float32)
    s = np.clip(s * hatch + edge, 0, 1)
    ox, oy = 528, 468
    a[oy : oy + s.shape[0], ox : ox + s.shape[1]] = np.maximum(a[oy : oy + s.shape[0], ox : ox + s.shape[1]], s)
    # Graphite: grainy, soft-edged, never fully opaque.
    rng = np.random.default_rng(7)
    grain = 0.75 + 0.25 * rng.random(a.shape)
    a = cv2.GaussianBlur(a * grain, (0, 0), 1.3) * 0.68
    return cv2.resize(a, (NOTE, NOTE), interpolation=cv2.INTER_AREA)


def main():
    # Pass 1: measure the note on every frame (frames are not kept: 4K is heavy).
    cap = cv2.VideoCapture(SRC)
    rects, quads = [], []
    while True:
        ok, f = cap.read()
        if not ok:
            break
        mk, r = find_note(f)
        rects.append(r)
        quads.append(note_quad(mk) if mk is not None and CURL_FROM <= len(rects) - 1 < WRITE_FROM else None)
    n = len(rects)
    rest = [r for r in rects[175:] if r]
    rest_c = np.mean([r[0] for r in rest], 0)
    rest_a = float(np.median([r[2] for r in rest]))
    # The note's "up": its edge nearest the top of the frame, at rest.
    box = cv2.boxPoints((tuple(rest_c), (NOTE, NOTE), rest_a))
    edges = [(box[i], box[(i + 1) % 4]) for i in range(4)]
    top = min(edges, key=lambda e: (e[0][1] + e[1][1]) / 2)
    (ax, ay), (bx, by) = sorted(top, key=lambda p: p[0])
    up_angle = math.degrees(math.atan2(by - ay, bx - ax))
    # Pose per frame: centre plus the minAreaRect angle unwrapped toward the neighbour's (walking back from rest).
    pose = [None] * n
    prev = up_angle
    for i in range(n - 1, WRITE_FROM - 1, -1):
        r = rects[i]
        if not r or min(r[1]) < 330:
            pose[i] = pose[i + 1] if i + 1 < n else None
            continue
        a = r[2] + 90 * round((prev - r[2]) / 90)
        pose[i] = (np.array(r[0]), a)
        prev = a
    layer = writing_layer()
    # Curled frames: match the quad's corners to the layer's, by continuity with the next frame's pose.
    src = np.float32([[0, 0], [NOTE, 0], [NOTE, NOTE], [0, NOTE]])
    homs = [None] * n
    nxt = None
    for i in range(WRITE_FROM - 1, CURL_FROM - 1, -1):
        q = quads[i]
        if q is None:
            continue
        if nxt is None:
            c, a = pose[WRITE_FROM]
            M = cv2.getRotationMatrix2D((NOTE / 2, NOTE / 2), -a, 1.0)
            M[:, 2] += c - NOTE / 2
            nxt = cv2.transform(src[None], M)[0]
        pred = nxt - nxt.mean(0) + q.mean(0)
        # Same winding as the prediction, then the rotation of corners that sits closest.
        wind = lambda p: float(cv2.contourArea(p.astype(np.float32), oriented=True))
        if wind(q) * wind(pred) < 0:
            q = q[::-1].copy()
        q = min((np.roll(q, k, 0) for k in range(4)), key=lambda r: float(np.linalg.norm(r - pred, axis=1).sum()))
        homs[i] = cv2.getPerspectiveTransform(src, q)
        nxt = q
    ink = np.array([92, 84, 78], np.float32) / 255  # graphite in BGR, multiplied onto the paper

    def composite(i, f):
        mk = find_note(f)[0]
        if mk is None:
            return recolour(f, None)
        inner = cv2.erode(mk, np.ones((9, 9), np.uint8))
        lifted = cv2.morphologyEx(f, cv2.MORPH_CLOSE, cv2.getStructuringElement(cv2.MORPH_ELLIPSE, (19, 19)))
        w = cv2.GaussianBlur(inner, (0, 0), 3).astype(np.float32)[..., None] / 255
        f = (f * (1 - w) + np.maximum(f, lifted) * w).astype(np.uint8)
        f = recolour(f, mk)
        if homs[i] is not None:
            al = cv2.warpPerspective(layer, homs[i], (3840, 2160), flags=cv2.INTER_LINEAR)
            c = cv2.perspectiveTransform(np.float32([[[NOTE / 2, NOTE / 2]]]), homs[i])[0, 0]
            nx = homs[i + 1] if homs[i + 1] is not None else None
            c2 = (cv2.perspectiveTransform(np.float32([[[NOTE / 2, NOTE / 2]]]), nx)[0, 0] if nx is not None
                  else (pose[i + 1][0] if pose[i + 1] is not None else c))
        elif pose[i] is not None:
            c, a = pose[i]
            M = cv2.getRotationMatrix2D((NOTE / 2, NOTE / 2), -a, 1.0)
            M[:, 2] += c - NOTE / 2
            al = cv2.warpAffine(layer, M, (3840, 2160), flags=cv2.INTER_LINEAR)
            c2 = pose[i + 1][0] if i + 1 < n and pose[i + 1] is not None else c
        else:
            return f
        # Motion blur along the note's travel while the hand moves it.
        if True:
            v = np.asarray(c2, np.float32) - np.asarray(c, np.float32)
            sp = float(np.hypot(*v))
            if sp > 4:
                k = int(min(15, sp * 0.3)) | 1
                kern = np.zeros((k, k), np.float32)
                cv2.line(kern, (k // 2 - int(v[0] / sp * k / 2), k // 2 - int(v[1] / sp * k / 2)),
                         (k // 2 + int(v[0] / sp * k / 2), k // 2 + int(v[1] / sp * k / 2)), 1, 1)
                al = cv2.filter2D(al, -1, kern / max(kern.sum(), 1))
        gate = cv2.GaussianBlur(cv2.erode(mk, np.ones((3, 3), np.uint8)), (0, 0), 1.2).astype(np.float32) / 255
        al = (al * gate)[..., None]
        return (f.astype(np.float32) * (1 - al * (1 - ink))).clip(0, 255).astype(np.uint8)

    # Pass 2: composite in order, streaming.
    cap = cv2.VideoCapture(SRC)
    if PREVIEW:
        want = [100, 143, 145, 147, 149, 152, 166, 200]
        tiles = []
        for i in range(n):
            ok, f = cap.read()
            if i in want:
                g = composite(i, f)
                if i == 200:
                    cv2.imwrite(OUT.replace(".jpg", "-full.jpg"), cv2.resize(g, (1920, 1080)))
                tiles.append(cv2.resize(g[900:2160, 2500:3640], (570, 630)))
        cv2.imwrite(OUT, np.vstack([np.hstack(tiles[:4]), np.hstack(tiles[4:8])]))
    else:
        # The edit: from 1.5 s (empty table) to the end, then the still tail ping-pongs to 11 s
        # so the fairy lights keep twinkling.
        mid = OUT.replace(".mp4", "-straight.mp4")
        ff = subprocess.Popen(["ffmpeg", "-v", "error", "-y", "-f", "rawvideo", "-pix_fmt", "bgr24", "-s", "3840x2160",
                               "-r", "24000/1001", "-i", "-", "-c:v", "libx264", "-preset", "medium", "-crf", "12",
                               "-pix_fmt", "yuv420p", mid], stdin=subprocess.PIPE)
        for i in range(n):
            ok, f = cap.read()
            if i >= 36:
                ff.stdin.write(composite(i, f).tobytes())
        ff.stdin.close()
        ff.wait()
        a, b = (175 - 36) / FPS, (n - 36) / FPS        # the still tail, in the straight file's time
        need = 11.0 - b
        loops = math.ceil(need / (b - a) / 2)
        parts = "".join(f"[r{k}][f{k}]" for k in range(loops))
        splits = "".join(f"[t{k}]" for k in range(loops * 2))
        chain = (f"[0:v]split=2[main][tail];[tail]trim={a:.4f}:{b:.4f},setpts=PTS-STARTPTS,split={loops * 2}{splits};"
                 + "".join(f"[t{2*k}]reverse[r{k}];[t{2*k+1}]null[f{k}];" for k in range(loops))
                 + f"[main]{parts}concat=n={1 + loops * 2}:v=1:a=0,trim=0:11,setpts=PTS-STARTPTS[v]")
        subprocess.run(["ffmpeg", "-v", "error", "-y", "-i", mid, "-filter_complex", chain, "-map", "[v]",
                        "-c:v", "libx264", "-preset", "slow", "-crf", "16", "-pix_fmt", "yuv420p",
                        "-movflags", "+faststart", OUT], check=True)
    print("up angle", round(up_angle, 2), "rest", rest_c.round(1), round(rest_a, 2))


if __name__ == "__main__":
    main()
