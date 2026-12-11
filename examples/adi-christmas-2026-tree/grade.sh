#!/usr/bin/env bash
# Applies the film's one grade to the shot in every root file, through the HyperFrames CLI.
# Warm candlelight push, deeper blacks, light grain and vignette, plus the blur pass the
# timeline animates (its inline --hf-color-grading-blur starts at 0).
set -euo pipefail
cd "$(dirname "$0")"
HF=${HF:-"npx --yes hyperframes@0.10.33"}
G='{"adjust":{"temperature":0.1,"contrast":0.08,"vibrance":0.1,"blacks":-0.06,"highlights":-0.05},"details":{"vignette":0.22,"grain":0.12},"effects":{"blur":0.8}}'
for file in index.html formats/vertical.html formats/portrait.html; do
  $HF media-treatment --project . --file "$file" --selector "#tree" --grading "$G" --apply --json >/dev/null
  echo "graded $file"
done
