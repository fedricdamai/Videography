#!/usr/bin/env bash
# Renders every delivery format. index.html is the 16:9 master; formats/*.html are the
# same scene mounted at 9:16 and 4:5. Each is swapped in as index.html in a temp copy.
set -euo pipefail
cd "$(dirname "$0")"
HF=${HF:-"npx --yes hyperframes@0.10.33"}
OUT=${OUT:-renders}
mkdir -p "$OUT"
[ -f assets/audio/chimes.wav ] || python3 audio/make_audio.py
$HF render . -o "$OUT/adi-christmas-2026-16x9.mp4"
for f in vertical portrait; do
  tmp=$(mktemp -d)
  cp -r assets compositions hyperframes.json meta.json "$tmp/"
  cp "formats/$f.html" "$tmp/index.html"
  if [ "$f" = vertical ]; then
    $HF render "$tmp" -o "$PWD/$OUT/adi-christmas-2026-9x16.mp4"
  else
    $HF snapshot "$tmp" --at 11.5 --out "$PWD/$OUT/portrait-snap" >/dev/null
  fi
  rm -rf "$tmp"
done
