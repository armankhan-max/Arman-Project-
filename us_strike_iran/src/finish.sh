#!/bin/bash
# mux + QC + 2-pass compress.  usage: finish.sh OUT_DIR BASENAME [VIDEO_KBPS]
set -e
W=$VIDEO_WORK/build; OUT=$1; NAME=$2; KB=${3:-1250}
ffmpeg -v error -y -i $W/video_noaudio.mp4 -i $W/audio/mix.wav -map 0:v -map 1:a -c:v copy -c:a aac -b:a 192k -shortest $W/${NAME}_FULL.mp4
cd $W
ffmpeg -v error -y -i ${NAME}_FULL.mp4 -c:v libx264 -preset slow -tune film -b:v ${KB}k -pass 1 -passlogfile $W/x264 -an -f mp4 /dev/null
ffmpeg -v error -y -i ${NAME}_FULL.mp4 -c:v libx264 -preset slow -tune film -b:v ${KB}k -maxrate $((KB*2))k -bufsize $((KB*4))k -pass 2 -passlogfile $W/x264 \
  -pix_fmt yuv420p -c:a aac -b:a 128k -movflags +faststart $OUT/$NAME.mp4
ls -la $OUT/$NAME.mp4
