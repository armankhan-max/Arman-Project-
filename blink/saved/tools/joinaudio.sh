# bash joinaudio.sh SUFFIX OUT.wav : joins build/mix_SUFFIX.wav of parts 1-7, every part exactly as long as its picture
cd ~/glassgirl/films; i=0; IN=""; FC=""; for n in 1:2808 2:3565 3:4839 4:4655 5:4256 6:3045 7:3715; do p=${n%%:*}; f=${n##*:}; s=$((f*2000)); IN="$IN -i blink$p/build/mix$1.wav"; FC="$FC[$i:a]aresample=48000,apad,atrim=end_sample=$s,asetpts=N/SR/TB[a$i];"; i=$((i+1)); done
ffmpeg -v error -y $IN -filter_complex "$FC[a0][a1][a2][a3][a4][a5][a6]concat=n=7:v=0:a=1[o]" -map "[o]" -ac 2 -c:a pcm_s16le "$2"; ffprobe -v error -show_entries format=duration -of csv=p=0 "$2"
