#!/bin/sh
# fin3d.sh gg01 "Name": render in two halves, mix, join
set -e
cd /home/claude/studio; mkdir -p out/v; T=$(python3 $1.py shots | grep -o "length [0-9.]*" | cut -d' ' -f2)
H=$(python3 -c "print(round($T/2*30)/30)"); python3 $1.py render out/v/$1-1.mp4 0 $H & python3 $1.py render out/v/$1-2.mp4 $H $(python3 -c "print(round($T*30)/30)"); wait
python3 audio_$1.py > /dev/null; ffmpeg -y -loglevel error -i audio/$1/mix_raw.wav -af loudnorm=I=-14:TP=-1.2:LRA=9 -ar 48000 audio/$1/mix.wav
printf "file '$1-1.mp4'\nfile '$1-2.mp4'\n" > out/v/$1.txt; ffmpeg -y -loglevel error -f concat -safe 0 -i out/v/$1.txt -i audio/$1/mix.wav -map 0:v -map 1:a -c:v copy -c:a aac -b:a 192k -shortest -movflags +faststart "out/$2.mp4"; ffprobe -v error -show_entries format=duration,size -of compact "out/$2.mp4"
