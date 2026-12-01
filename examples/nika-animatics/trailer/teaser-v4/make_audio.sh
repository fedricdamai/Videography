#!/bin/bash
# Build the audio for teaser v4 from the Flow B draft and the Mixkit track.
# Usage: bash make_audio.sh DRAFT.mp4 [music.mp3]
#   assets/streamer.wav  his line "50x long, right now." with "right now" echoing out under the card
#   assets/bed.wav       one continuous music bed: eases down under his voice, swells back through
#                        "Life is busy.", full again on the drop at 6.29 s ("Something new is coming.")
set -e
cd "$(dirname "$0")"
DRAFT=$1; MUSIC=${2:-../../flow-b/assets/music.mp3}
A=assets

# His line: draft 19.25 s for 1.48 s. "right now" sits at 0.62-1.40 s inside it.
# Echo: the phrase repeats twice, each quieter and darker, spilling into the card.
ffmpeg -v error -y -ss 19.25 -t 1.48 -i "$DRAFT" -vn -ac 2 -ar 48000 -filter_complex "
  [0:a]asplit=2[dry][src];
  [dry]afade=t=in:d=0.02,afade=t=out:st=1.42:d=0.06[d];
  [src]atrim=start=0.62:end=1.42,asetpts=PTS-STARTPTS,afade=t=out:st=0.74:d=0.06,highpass=f=250,asplit=2[e1][e2];
  [e1]lowpass=f=4000,volume=0.45,adelay=1400:all=1[x1];
  [e2]lowpass=f=2400,volume=0.2,adelay=2180:all=1[x2];
  [d][x1][x2]amix=inputs=3:normalize=0:duration=longest" $A/streamer.wav

# Music: one take from 5.645 s so the drop (11.935 s) lands at 6.29 s. Volume envelope, no jumps.
ffmpeg -v error -y -ss 5.645 -t 9.7 -i "$MUSIC" -ac 2 -ar 48000 -af "
  volume='if(lt(t,2.80),1,if(lt(t,2.95),1-(t-2.80)/0.15*0.78,if(lt(t,4.50),0.22,if(lt(t,6.25),0.22+(t-4.50)/1.75*0.78,1))))':eval=frame,
  afade=t=in:d=0.2,afade=t=out:st=8.8:d=0.9" $A/bed.wav
echo "audio ready"
