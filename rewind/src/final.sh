#!/bin/bash
# join chunks + sound + captions -> ../Et_Si_Tu_Pouvais_Revenir_5_Minutes_En_Arriere.mp4 (kept under 95 MB)
set -e; W=$VIDEO_WORK; O=$(dirname "$0")/../Et_Si_Tu_Pouvais_Revenir_5_Minutes_En_Arriere
ls $W/parts2/c????.mp4 | sed "s/.*/file '&'/" > $W/list.txt
python "$(dirname "$0")/srt.py" "$O.fr.srt"
ffmpeg -v error -y -f concat -safe 0 -i $W/list.txt -i $W/build/mix.wav -map 0:v -map 1:a -c:v copy -c:a aac -b:a 256k -shortest -movflags +faststart $W/master.mp4
D=$(ffprobe -v error -show_entries format=duration -of csv=p=0 $W/master.mp4); B=$(python -c "print(int(90*8*1024*1.024/$D-165))")
X="-c:v libx264 -preset medium -b:v ${B}k -maxrate $((B*3))k -bufsize $((B*6))k -pix_fmt yuv420p -color_primaries bt709 -color_trc bt709 -colorspace bt709 -passlogfile $W/2p"
ffmpeg -v error -y -i $W/master.mp4 $X -pass 1 -an -f null -; ffmpeg -v error -y -i $W/master.mp4 -i $W/build/mix.wav -map 0:v -map 1:a $X -pass 2 -c:a aac -b:a 160k -shortest -movflags +faststart "$O.mp4"; ls -la "$O.mp4"
