#!/usr/bin/env bash
# Rebuilds the licensed media that stays out of git. Footage and music are from Mixkit
# (Mixkit Stock Video / Stock Music Free License: commercial use, no attribution needed).
# Fonts: copy StaffXXXCondensed-Bold.otf, Staff-Regular.otf, Staff-Medium.otf from the ADI font kit into assets/fonts/.
set -euo pipefail
cd "$(dirname "$0")"
mkdir -p assets/footage assets/audio .src
# "Christmas tree with ornaments" (Mixkit 2710), one continuous 9s take.
[ -f .src/2710.mp4 ] || curl -sfL -o .src/2710.mp4 "https://assets.mixkit.co/videos/2710/2710-2160.mp4"
ffmpeg -v error -y -ss 0.5 -i .src/2710.mp4 -t 9.0 -an -vf "fps=30,scale=3840:2160,format=yuv420p" \
  -c:v libx264 -preset slow -crf 17 -movflags +faststart assets/footage/tree.mp4
# "Tinsel and Mistletoe" by Ahjay Stelino. From 79.75s, so its final chord lands on the headline at 5.4s.
[ -f .src/93.mp3 ] || curl -sfL -o .src/93.mp3 "https://assets.mixkit.co/music/93/93.mp3"
ffmpeg -v error -y -ss 79.75 -t 9.0 -i .src/93.mp3 \
  -af "afade=t=in:st=0:d=0.25,afade=t=out:st=8.1:d=0.9,loudnorm=I=-14:TP=-1.5:LRA=11" \
  -ar 48000 -c:a aac -b:a 256k assets/audio/music.m4a
# Reflection map for the ADI ornament: the tree itself, heavily blurred.
mkdir -p assets/env
ffmpeg -v error -y -ss 4 -i assets/footage/tree.mp4 -frames:v 1 -vf "scale=1024:512,gblur=sigma=18,eq=brightness=0.04:saturation=1.2" assets/env/tree-env.jpg
echo "media ready"
