#!/bin/bash
# Render the full video in N parallel chunks, then concat + mux audio.
S=/tmp/claude-0/s/101591319666/scratchpad
P=/home/user/Arman-Project-/french_whatif
NJ=${1:-3}
DUR=$(python3 -c "import json;print(json.load(open('$S/build/timeline.json'))['dur'])")
TOT=$(python3 -c "print(int($DUR*25))")
mkdir -p $S/chunks; rm -f $S/chunks/*.mp4 $S/chunks/*.log
STEP=$(( (TOT + NJ - 1) / NJ ))
cd $P
for ((k=0;k<NJ;k++)); do
  A=$((k*STEP)); B=$(( (k+1)*STEP )); [ $B -gt $TOT ] && B=$TOT
  node render.mjs --build=$S/build --from=$A --to=$B --out=$S/chunks/c$k.mp4 > $S/chunks/c$k.log 2>&1 &
done
wait
ls $S/chunks/c*.mp4 | sort -V | sed "s/^/file '/;s/$/'/" > $S/chunks/list.txt
ffmpeg -v error -y -f concat -safe 0 -i $S/chunks/list.txt -c copy $S/build/video.mp4
ffmpeg -v error -y -i $S/build/video.mp4 -i $S/build/mix.wav -c:v copy -c:a aac -b:a 192k -shortest -movflags +faststart $S/build/final.mp4
echo DONE $(du -h $S/build/final.mp4)
