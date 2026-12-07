#!/usr/bin/env bash
# Full build: narration -> plan -> 4 parallel video parts -> soundtrack -> final MP4 + thumbnail.
set -euo pipefail
cd "$(dirname "$0")"
mkdir -p build
python tts.py --out build/voice
python render.py plan > build/plan.log
N=$(python -c "from beats import BEATS; print(len(BEATS))")
Q=$(( (N + 3) / 4 ))
for k in 0 1 2 3; do
  a=$(( k * Q )); b=$(( (k + 1) * Q )); [ $b -gt $N ] && b=$N
  python render.py seg $a $b build/part$k.mp4 > build/part$k.log 2>&1 &
done
wait
python mix.py
printf "file 'part0.mp4'\nfile 'part1.mp4'\nfile 'part2.mp4'\nfile 'part3.mp4'\n" > build/parts.txt
ffmpeg -y -v error -f concat -safe 0 -i build/parts.txt -c copy build/video_only.mp4
ffmpeg -y -v error -i build/video_only.mp4 -i build/mix.wav -map 0:v -map 1:a -c:v copy -c:a aac -b:a 192k \
  -movflags +faststart -shortest senior_news_2027_FULL.mp4
python thumbnail.py
