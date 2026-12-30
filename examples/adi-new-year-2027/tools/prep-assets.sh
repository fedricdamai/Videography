#!/usr/bin/env bash
# Rebuild the assets taken from the v1 film. They stay out of git.
# Usage: tools/prep-assets.sh "/path/to/ADI Happy New Year 2027 v1.mp4"
set -euo pipefail
SRC="$(realpath "$1")"; ROOT="$(cd "$(dirname "$0")/.." && pwd)"
ffmpeg -v error -y -i "$SRC" -t 3.04 -an -c:v libx264 -crf 8 -preset slow -pix_fmt yuv420p -r 25 "$ROOT/assets/intro.mp4"
cp "$ROOT/../../.claude/skills/media-use/audio/assets/sfx/sparkle.mp3" "$ROOT/assets/sfx-sparkle.mp3"
W="$(mktemp -d)"; ln -s "$SRC" "$W/in.mp4"; cd "$W"
python3 -I "$ROOT/tools/plate.py" in.mp4 plate.png
python3 -I "$ROOT/tools/fix.py" in.mp4
python3 -I - <<'PY'
import subprocess, numpy as np
o=subprocess.run(['ffmpeg','-v','error','-ss','10.8','-to','12.8','-i','in.mp4','-f','rawvideo','-pix_fmt','rgb24','-'],capture_output=True).stdout
np.save('end.npy',np.frombuffer(o,np.uint8).reshape(-1,1080,1920,3).astype(np.float32).mean(0))
PY
python3 -I "$ROOT/tools/alpha.py"
python3 -I "$ROOT/tools/heal.py" in.mp4 healed.wav
ffmpeg -v error -y -i healed.wav -c:a aac -b:a 256k "$ROOT/assets/music-v1-clean.m4a"
cp plate_clean.png "$ROOT/assets/plate.png"; cp y2027.png "$ROOT/assets/y2027.png"; cp logo.png "$ROOT/assets/logo.png"
