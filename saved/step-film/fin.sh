# finish + preview of one part without voice: fin.sh N
cd ~/glassgirl/films/step$1; . ../../env/picture/bin/activate; S=/tmp/claude-0/s/069639700531/scratchpad
python anim/finish.py build/part$1_novoice.mp4 > build/finish.log 2>&1; tail -n 1 build/finish.log
python ../../pages.py build/part$1_novoice.mp4 1.6 build/pg
ffmpeg -v error -y -i build/part$1_novoice.mp4 -c:v libx264 -preset veryfast -crf 25 -maxrate 3M -bufsize 6M -pix_fmt yuv420p -c:a copy -movflags +faststart $S/part$1_picture_music_only.mp4; ls -la $S/*.mp4
