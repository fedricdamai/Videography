#!/usr/bin/env bash
# Applies the film's one grade to every shot in every root file, through the HyperFrames CLI.
# Warm candlelight push, deeper blacks, light grain and vignette. s5 also carries the
# blur pass that the timeline animates (its inline --hf-color-grading-blur starts at 0).
set -euo pipefail
cd "$(dirname "$0")"
HF=${HF:-"npx --yes hyperframes@0.10.33"}
BASE='"adjust":{"temperature":0.1,"contrast":0.08,"vibrance":0.1,"blacks":-0.06,"highlights":-0.05},"details":{"vignette":0.22,"grain":0.12}'
for file in index.html formats/vertical.html formats/portrait.html; do
  for s in s1 s2 s3 s4; do
    $HF media-treatment --project . --file "$file" --selector "#$s" --grading "{$BASE}" --apply --json >/dev/null
  done
  $HF media-treatment --project . --file "$file" --selector "#s5" --grading "{$BASE,\"effects\":{\"blur\":0.8}}" --apply --json >/dev/null
  echo "graded $file"
done
