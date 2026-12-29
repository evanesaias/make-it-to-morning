#!/bin/sh
# ./finish.sh ep02 "Night 2 - Short Name"  -> out/<name>.mp4  (render in two halves, sound, join)
# ./finish.sh ep02 "Night 2 - Short Name" sound  -> only the sound changed: keep the pictures, mix again, join
# ./finish.sh ep02 x pictures  -> only draw the pictures (in the background, while you write the sound), then "sound"
set -e
cd /home/claude/studio; E=$1; N=$2; ONLY=$3; mkdir -p out/v
S=$(python3 -c "
import sys; sys.argv=['x']
import importlib; E=importlib.import_module('$E'); S=[round(a*30)/30 for a in E.STARTS]; print(min(S,key=lambda a:abs(a-E.TOTAL/2)), round(E.TOTAL*30)/30)")
set -- $S
if [ "$ONLY" != sound ]; then
python3 $E.py render out/v/$E-1.mp4 0 $1 & P=$!
python3 $E.py render out/v/$E-2.mp4 $1 $2; wait $P
fi
[ "$ONLY" = pictures ] && { echo "$E drawn"; exit 0; }
python3 audio_$E.py
ffmpeg -y -loglevel error -i audio/$E/mix_raw.wav -af loudnorm=I=-14:TP=-1.2:LRA=9 -ar 48000 audio/$E/mix.wav
printf "file '$E-1.mp4'\nfile '$E-2.mp4'\n" > out/v/$E.txt
ffmpeg -y -loglevel error -f concat -safe 0 -i out/v/$E.txt -i audio/$E/mix.wav -map 0:v -map 1:a -c:v copy -c:a aac -b:a 192k -shortest -movflags +faststart "out/$N.mp4"
ffprobe -v error -show_entries format=duration,size -of compact "out/$N.mp4"
