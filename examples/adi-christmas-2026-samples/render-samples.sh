#!/usr/bin/env bash
# Renders all four 4:5 scenes into renders/ for the client to pick from.
set -euo pipefail
cd "$(dirname "$0")"
HF=${HF:-"npx --yes hyperframes@0.10.33"}
mkdir -p renders
for v in fireplace trees moon star; do
  tmp=$(mktemp -d)
  cp -r assets hyperframes.json meta.json "$tmp/"
  if [ "$v" = fireplace ]; then cp index.html "$tmp/"; else cp "variants/$v.html" "$tmp/index.html"; fi
  $HF render "$tmp" -o "$PWD/renders/adi-christmas-$v-4x5.mp4" --workers 4
  rm -rf "$tmp"
done
