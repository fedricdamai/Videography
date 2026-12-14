"""Builds the gift-tag plate: Mixkit 4887 (4K) with the sticky note's pencil writing
("DEAR MOM!") replaced by a pencilled MERRY CHRISTMAS! signed with the ADI symbol.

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

SRC, OUT = sys.argv[1], sys.argv[2]
PREVIEW = "--preview" in sys.argv
FPS = 24000 / 1001
ROI = (2200, 600)          # x, y of the search window (the gift side of the frame)
WRITE_FROM = 150           # first frame the note is fully in view and flat enough to carry writing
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
    rects = []
    while True:
        ok, f = cap.read()
        if not ok:
            break
        rects.append(find_note(f)[1])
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
    ink = np.array([92, 84, 78], np.float32) / 255  # graphite in BGR, multiplied onto the paper

    def composite(i, f):
        mk = find_note(f)[0]
        if mk is None:
            return f
        inner = cv2.erode(mk, np.ones((9, 9), np.uint8))
        lifted = cv2.morphologyEx(f, cv2.MORPH_CLOSE, cv2.getStructuringElement(cv2.MORPH_ELLIPSE, (19, 19)))
        w = cv2.GaussianBlur(inner, (0, 0), 3).astype(np.float32)[..., None] / 255
        f = (f * (1 - w) + np.maximum(f, lifted) * w).astype(np.uint8)
        if pose[i] is None:
            return f
        c, a = pose[i]
        M = cv2.getRotationMatrix2D((NOTE / 2, NOTE / 2), -a, 1.0)
        M[:, 2] += c - NOTE / 2
        al = cv2.warpAffine(layer, M, (3840, 2160), flags=cv2.INTER_LINEAR)
        # Motion blur along the note's travel while the hand moves it.
        if i + 1 < n and pose[i + 1] is not None:
            v = pose[i + 1][0] - c
            sp = float(np.hypot(*v))
            if sp > 1.5:
                k = int(min(31, sp * 0.8)) | 1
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
        want = [130, 145, 150, 154, 158, 166, 175, 200]
        tiles = []
        for i in range(n):
            ok, f = cap.read()
            if i in want:
                tiles.append(cv2.resize(composite(i, f)[900:2160, 2500:3640], (570, 630)))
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


main()
