#!/bin/sh
# mux rendered video + mix, QC, and 2-pass encode for GitHub (<95 MB)
set -e
cd "$VIDEO_WORK"
NAME=The_Most_Dangerous_Street_Foods_Ever_Sold
B=build
ffmpeg -v error -y -i $B/video_noaudio.mp4 -i $B/audio/mix.wav -map 0:v -map 1:a -c:v copy -c:a aac -b:a 192k -shortest $B/${NAME}_FULL.mp4
echo "== blackdetect"
ffmpeg -v info -i $B/${NAME}_FULL.mp4 -vf "blackdetect=d=0.5:pix_th=0.10" -an -f null - 2>&1 | grep -o "black_start.*" || true
echo "== freezedetect"
ffmpeg -v info -i $B/${NAME}_FULL.mp4 -vf "freezedetect=n=0.001:d=2.5" -an -f null - 2>&1 | grep -o "freeze_start.*\|freeze_duration.*" || true
DUR=$(ffprobe -v error -show_entries format=duration -of csv=p=0 $B/${NAME}_FULL.mp4)
echo "duration $DUR"
cd $B
ffmpeg -v error -y -i ${NAME}_FULL.mp4 -c:v libx264 -preset slow -b:v 650k -pass 1 -passlogfile x264pass -an -f mp4 /dev/null
ffmpeg -v error -y -i ${NAME}_FULL.mp4 -c:v libx264 -preset slow -b:v 650k -pass 2 -passlogfile x264pass -pix_fmt yuv420p -c:a aac -b:a 128k -movflags +faststart ${NAME}.mp4
ls -la ${NAME}.mp4
