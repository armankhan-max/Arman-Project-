#!/usr/bin/env bash
# Full pipeline: voice -> captions -> frames -> soundtrack -> final mp4.
# Needs: node + playwright (chromium), ffmpeg, python3 with numpy/scipy (+ kokoro-onnx, faster-whisper for a new voice).
set -euo pipefail
cd "$(dirname "$0")"
FR=${FRAMES_DIR:-./_frames}
mkdir -p "$FR"
JOBS=${JOBS:-3}
N=1698   # 56.6 s at 30 fps
STEP=$(( (N + JOBS - 1) / JOBS ))
for ((i=0; i<JOBS; i++)); do
  a=$((i*STEP)); b=$(( (i+1)*STEP < N ? (i+1)*STEP : N ))
  node render.mjs frames "$FR" $a $b 1 > "$FR/worker$i.log" 2>&1 &
done
wait
python3 audio_mix.py --voice audio/voice.wav --out audio/mix.wav
ffmpeg -y -v error -framerate 30 -i "$FR/f%05d.jpg" -i audio/mix.wav \
  -c:v libx264 -preset slow -crf 19 -pix_fmt yuv420p -movflags +faststart \
  -af loudnorm=I=-14:TP=-1.5 -c:a aac -b:a 192k -ar 48000 -shortest airport_luggage_short.mp4
echo "done -> airport_luggage_short.mp4"
