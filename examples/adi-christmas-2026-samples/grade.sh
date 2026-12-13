#!/usr/bin/env bash
# Grades each scene through the HyperFrames CLI, toward the references' night blue and warm gold.
set -euo pipefail
cd "$(dirname "$0")"
HF=${HF:-"npx --yes hyperframes@0.10.33"}
grade() { $HF media-treatment --project . --file "$1" --selector "#scene" --grading "$2" --apply --json >/dev/null && echo "graded $1"; }
grade index.html          '{"adjust":{"contrast":0.12,"blacks":-0.12,"highlights":-0.08},"details":{"vignette":0.32,"grain":0.08}}'
grade variants/trees.html '{"adjust":{"contrast":0.1,"blacks":-0.06},"details":{"vignette":0.28,"grain":0.08}}'
grade variants/moon.html  '{"adjust":{"exposure":-0.7,"temperature":-0.6,"contrast":0.2,"blacks":-0.08},"details":{"vignette":0.3,"grain":0.08}}'
grade variants/star.html  '{"adjust":{"contrast":0.12,"blacks":-0.08,"temperature":-0.08},"details":{"vignette":0.3,"grain":0.08}}'
