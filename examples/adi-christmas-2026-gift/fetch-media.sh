#!/usr/bin/env bash
# Rebuilds the media that stays out of git, then the gift-tag plate.
# Footage and music: Mixkit (Stock Video / Stock Music Free License: commercial use, no attribution).
# Handwriting: Reenie Beanie (SIL Open Font License), from the google/fonts repository.
set -euo pipefail
cd "$(dirname "$0")"
mkdir -p .src assets/footage assets/audio
# "Frame with Christmas decorations and a wrapped gift" (Mixkit 4887), 4K.
[ -f .src/4887.mp4 ] || curl -sfL -o .src/4887.mp4 "https://assets.mixkit.co/videos/4887/4887-2160.mp4"
[ -f .src/ReenieBeanie.ttf ] || curl -sfL -o .src/ReenieBeanie.ttf "https://raw.githubusercontent.com/google/fonts/main/ofl/reeniebeanie/ReenieBeanie.ttf"
# The official symbol as a bitmap, for the pencil doodle on the tag.
[ -f .src/symbol.png ] || node tools/symbol.cjs assets/logo/adi-white-mono.svg .src/symbol.png
../../.venv/bin/python -I tools/tag_plate.py .src/4887.mp4 assets/footage/gift.mp4
# "Tinsel and Mistletoe" by Ahjay Stelino: its final chord lands as the hand presses the tag down (5.45 s).
[ -f .src/93.mp3 ] || curl -sfL -o .src/93.mp3 "https://assets.mixkit.co/music/93/93.mp3"
ffmpeg -v error -y -ss 79.69 -t 11.0 -i .src/93.mp3 \
  -af "afade=t=in:st=0:d=0.4,afade=t=out:st=9.6:d=1.4,loudnorm=I=-14:TP=-1.5:LRA=11" \
  -ar 48000 -c:a aac -b:a 256k assets/audio/music.m4a
echo "media ready"
