#!/usr/bin/env bash
# Rebuilds the media that stays out of git. Footage and music are from Mixkit
# (Mixkit Stock Video / Stock Music Free License: commercial use, no attribution needed).
# Clips without a free HD file are used at the free 720p size.
# Fonts: copy StaffXXXCondensed-Bold.otf, Staff-Regular.otf, Staff-Medium.otf from the ADI font kit into assets/fonts/.
set -euo pipefail
cd "$(dirname "$0")"
mkdir -p assets/footage assets/audio .src
get() { # id resolution start name
  [ -f ".src/$1.mp4" ] || curl -sfL -o ".src/$1.mp4" "https://assets.mixkit.co/videos/$1/$1-$2.mp4"
  ffmpeg -v error -y -ss "$3" -i ".src/$1.mp4" -t 8.0 -an \
    -vf "fps=30,scale=1920:1080:flags=lanczos,format=yuv420p" \
    -c:v libx264 -preset slow -crf 16 -movflags +faststart "assets/footage/$4.mp4"
}
get 2707 1080 1 fireplace    # "A fireplace lit at Christmas time"
get 30570 720 2 trees        # "Star shining on the top of Christmas trees"
get 3350 1080 1 moon         # "Moon in the sky, a snowy forest"
get 18793 720 1 star         # "Christmas tree with a very bright star"
# "Tinsel and Mistletoe" by Ahjay Stelino. From 82.14s, so its final chord lands as the headline completes (3.0s).
[ -f .src/93.mp3 ] || curl -sfL -o .src/93.mp3 "https://assets.mixkit.co/music/93/93.mp3"
ffmpeg -v error -y -ss 82.14 -t 8.0 -i .src/93.mp3 \
  -af "afade=t=in:st=0:d=0.3,afade=t=out:st=6.6:d=1.4,loudnorm=I=-14:TP=-1.5:LRA=11" \
  -ar 48000 -c:a aac -b:a 256k assets/audio/music.m4a
echo "media ready"
