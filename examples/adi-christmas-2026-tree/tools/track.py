"""Tracks how the tree moves around the ornament's hanging point, so the ADI ornament
stays attached to its branch. Writes formats/track.json: [[t, x, y], ...] in source
(3840x2160) pixels, one entry per frame. Run: python tools/track.py X Y T
(X, Y = hang point in source pixels at film time T)."""
import cv2, json, sys, numpy as np
X, Y, T = float(sys.argv[1]), float(sys.argv[2]), float(sys.argv[3])
cap = cv2.VideoCapture("assets/footage/tree.mp4"); frames = []
while True:
    ok, f = cap.read()
    if not ok: break
    frames.append(cv2.cvtColor(cv2.resize(f, (1920, 1080)), cv2.COLOR_BGR2GRAY))
fps, n, s = 30.0, len(frames), 0.5   # tracking at half resolution
k0 = int(round(T * fps)); x, y = X * s, Y * s
lk = dict(winSize=(31, 31), maxLevel=4, criteria=(cv2.TERM_CRITERIA_EPS | cv2.TERM_CRITERIA_COUNT, 30, 0.01))
def run(order):
    px, py, out = x, y, {}
    out[order[0]] = (px, py)
    for a, b in zip(order, order[1:]):
        m = np.zeros_like(frames[a]); r = 130
        cv2.rectangle(m, (int(px - r), int(py - r)), (int(px + r), int(py + r)), 255, -1)
        p = cv2.goodFeaturesToTrack(frames[a], 120, 0.01, 6, mask=m)
        q, st, _ = cv2.calcOpticalFlowPyrLK(frames[a], frames[b], p, None, **lk)
        back, st2, _ = cv2.calcOpticalFlowPyrLK(frames[b], frames[a], q, None, **lk)
        good = (st.ravel() == 1) & (st2.ravel() == 1) & (np.linalg.norm((back - p).reshape(-1, 2), axis=1) < 0.6)
        d = np.median((q - p).reshape(-1, 2)[good], axis=0)
        px, py = px + d[0], py + d[1]; out[b] = (px, py)
    return out
pts = {**run(list(range(k0, -1, -1))), **run(list(range(k0, n)))}
track = [[round(i / fps, 4), round(float(pts[i][0]) / s, 1), round(float(pts[i][1]) / s, 1)] for i in range(n)]
json.dump(track, open("formats/track.json", "w"))
print(n, "frames; start", track[0], "at T", track[k0], "end", track[-1])
