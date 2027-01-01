# bash dubretake.sh LANG KEYS SEEDS : takes of some lines and what is heard in each
cd ~/glassgirl/films/dub; for k in ${2//,/ }; do rm -f takes/$1/${k}_*; done; ~/glassgirl/env/dub/bin/python ~/glassgirl/dubpick.py $1 $2 $3 > check/pick_$1.log 2>&1; TAKES=1 TH=2 OMP_WAIT_POLICY=passive ~/glassgirl/env/listen/bin/python ~/glassgirl/dubcheck.py $1 $2 2>&1
