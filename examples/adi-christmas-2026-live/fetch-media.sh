#!/usr/bin/env bash
# Rebuilds the licensed media that stays out of git. Footage and music are from Mixkit
# (Mixkit Stock Video / Stock Music Free License: commercial use, no attribution needed).
# Fonts: copy StaffXXXCondensed-Bold.otf, Staff-Regular.otf, Staff-Medium.otf from the ADI font kit into assets/fonts/.
set -euo pipefail
cd "$(dirname "$0")"
mkdir -p assets/footage assets/audio .src
get() { [ -f ".src/$1.mp4" ] || curl -sfL -o ".src/$1.mp4" "https://assets.mixkit.co/videos/$1/$1-2160.mp4"; }
cut() { ffmpeg -v error -y -ss "$2" -i ".src/$1.mp4" -t "$3" -an -vf "fps=30,scale=3840:2160,format=yuv420p" \
  -c:v libx264 -preset slow -crf 17 -movflags +faststart "assets/footage/$4.mp4"; }
for id in 42072 44575 42143 2735 2710; do get $id; done
cut 42072 3.0 1.8 s1-garland     # hands draping a garland on a lit tree
cut 44575 2.0 1.8 s2-ornament    # Christmas sweater, hanging an ornament
cut 42143 0.9 1.4 s3-toast       # glasses clinking at Christmas dinner
cut 2735 12.4 1.4 s4-fireside    # marshmallows by the fire
cut 2710 2.0 7.0 s5-tree         # ornaments and lights, defocuses under the greeting
# "Tinsel and Mistletoe" by Ahjay Stelino. From 78.6s, so the final chord lands at 6.55s.
[ -f .src/93.mp3 ] || curl -sfL -o .src/93.mp3 "https://assets.mixkit.co/music/93/93.mp3"
ffmpeg -v error -y -ss 78.6 -t 12.0 -i .src/93.mp3 \
  -af "afade=t=in:st=0:d=0.18,afade=t=out:st=11.2:d=0.8,loudnorm=I=-14:TP=-1.5:LRA=11" \
  -ar 48000 -c:a aac -b:a 256k assets/audio/music.m4a
echo "media ready"
