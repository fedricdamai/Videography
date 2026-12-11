#!/usr/bin/env bash
# Renders the 16:9 and 9:16 MP4s and the 4:5 final-frame PNG into renders/.
set -euo pipefail
cd "$(dirname "$0")"
HF=${HF:-"npx --yes hyperframes@0.10.33"}
mkdir -p renders
$HF render . -o renders/adi-christmas-2026-live-16x9.mp4
for f in vertical portrait; do
  tmp=$(mktemp -d)
  cp -r assets compositions hyperframes.json meta.json "$tmp/"
  cp "formats/$f.html" "$tmp/index.html"
  if [ "$f" = vertical ]; then
    $HF render "$tmp" -o "$PWD/renders/adi-christmas-2026-live-9x16.mp4"
  else
    $HF snapshot "$tmp" --at 11.6 --no-end --out "$tmp/snap" >/dev/null
    cp "$tmp/snap/"*11.6s.png renders/adi-christmas-2026-live-4x5.png
  fi
  rm -rf "$tmp"
done
