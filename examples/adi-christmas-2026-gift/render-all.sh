#!/usr/bin/env bash
# Renders 16:9, 9:16 and 4:5 MP4s plus the 4:5 final-frame PNG into renders/.
set -euo pipefail
cd "$(dirname "$0")"
HF=${HF:-"npx --yes hyperframes@0.10.33"}
mkdir -p renders
$HF render . -o renders/adi-christmas-2026-16x9.mp4 --workers 4
for f in vertical portrait; do
  tmp=$(mktemp -d)
  cp -r assets hyperframes.json meta.json "$tmp/"
  cp "formats/$f.html" "$tmp/index.html"
  if [ "$f" = vertical ]; then
    $HF render "$tmp" -o "$PWD/renders/adi-christmas-2026-9x16.mp4" --workers 4
  else
    $HF render "$tmp" -o "$PWD/renders/adi-christmas-2026-4x5.mp4" --workers 4
    $HF snapshot "$tmp" --at 10.8 --no-end --out "$tmp/snap" >/dev/null
    cp "$tmp/snap/"*10.8s.png renders/adi-christmas-2026-4x5.png
  fi
  rm -rf "$tmp"
done
