#!/usr/bin/env bash
# One warm grade on the plate in every root file: the cool daylight table pulled toward
# lamplight, a touch more contrast and colour, light grain and vignette.
set -euo pipefail
cd "$(dirname "$0")"
HF=${HF:-"npx --yes hyperframes@0.10.33"}
G='{"adjust":{"temperature":0.9,"tint":-0.12,"contrast":0.12,"vibrance":0.12,"highlights":-0.08,"blacks":-0.04},"wheels":{"midtones":{"hue":35,"amount":0.22,"level":0},"highlights":{"hue":38,"amount":0.28,"level":0}},"details":{"vignette":0.24,"grain":0.08}}'
for file in index.html formats/vertical.html formats/portrait.html; do
  $HF media-treatment --project . --file "$file" --selector "#gift" --grading "$G" --apply --json >/dev/null
  echo "graded $file"
done
