# oldsh.sh N : one sheet of all old shots, 1 frame each
cd ~/glassgirl/films/step$1; . ../../env/picture/bin/activate; for S in $2; do python anim/stage.py sheet $S build/o$S.jpg 1 2>&1 | grep -v -i font | tail -3; done
