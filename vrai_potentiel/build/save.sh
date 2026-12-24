D=/home/user/Arman-Project-/start_from_zero; F=/tmp/claude-0/s/326144756076/scratchpad/film
mkdir -p $D/anim $D/sets $D/shots $D/notes $D/tts $D/sfx $D/build $D/vo
cp $F/anim/*.py $D/anim/; cp $F/sets/*.py $D/sets/; cp $F/shots/*.py $D/shots/; cp $F/notes/* $D/notes/
cp $F/tts/*.py $D/tts/; cp $F/sfx/make.py $D/sfx/; cp $F/build/*.sh $F/build/look.py $F/build/lev.py $F/build/chk.py $D/build/
for w in $F/vo/*.wav; do n=$(basename $w .wav); [ -f $D/vo/$n.ogg ] || ffmpeg -nostdin -v error -y -i $w -c:a libopus -b:a 96k $D/vo/$n.ogg; done; cp $F/vo/lines.json $D/vo/
