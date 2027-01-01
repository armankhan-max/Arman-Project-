# bash dubfinish.sh LANG NAME : voice on time + music + effects for parts 1-7, joined to an mp3 exactly as long as the film
cd ~/glassgirl/films; source ~/glassgirl/env/picture/bin/activate; python ../dubjoin.py $1 || exit 1
for i in 1 2 3 4 5 6 7; do (cd blink$i; VOX=vo/dub_$1.wav OUTN=_$1 nice python anim/build.py audio 2>&1 | grep -E "Error|missing sfx \{" ) & [ $((i%2)) = 0 ] && wait; done; wait
mkdir -p dub/out; bash ../joinaudio.sh _$1 dub/out/$1.wav; ffmpeg -v error -y -i dub/out/$1.wav -c:a libmp3lame -b:a 192k -id3v2_version 3 dub/out/$2.mp3
echo $2 $(ffprobe -v error -show_entries format=duration -of csv=p=0 dub/out/$2.mp3) $(ffmpeg -hide_banner -nostats -i dub/out/$2.mp3 -af ebur128=peak=true -f null - 2>&1 | tail -12 | grep -E "I:|Peak" | tr -d '\n')
