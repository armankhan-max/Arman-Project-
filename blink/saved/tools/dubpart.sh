# bash dubpart.sh LANG NAME PARTS : some parts again after a corrected line, then the whole mp3
cd ~/glassgirl/films; source ~/glassgirl/env/picture/bin/activate; for i in $3; do python ../dubjoin.py $1 $i; (cd blink$i; VOX=vo/dub_$1.wav OUTN=_$1 python anim/build.py audio 2>&1 | grep Error); done
bash ../joinaudio.sh _$1 dub/out/$1.wav >/dev/null; ffmpeg -v error -y -i dub/out/$1.wav -c:a libmp3lame -b:a 192k dub/out/$2.mp3; cp dub/out/$2.mp3 /home/user/Arman-Project-/blink/audio/; echo $2 $(ffprobe -v error -show_entries format=duration -of csv=p=0 dub/out/$2.mp3)
