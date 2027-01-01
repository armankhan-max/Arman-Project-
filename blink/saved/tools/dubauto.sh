# bash dubauto.sh LANG NAME : waits for the voice, listens to it again, speaks wrong groups once more, then makes the mp3
cd ~/glassgirl/films/dub; export OMP_WAIT_POLICY=passive; while ! grep -q "^DONE $1" gen_$1.log 2>/dev/null; do sleep 8; done
exec 9>/tmp/dubauto.lock; flock 9; P=~/glassgirl/env/listen/bin/python
TH=2 $P ../../dubcheck.py $1 > check/$1.txt 2>&1; B=$(grep ^CHECK check/$1.txt | sed 's/.*bad //')
if [ -n "$B" ]; then mkdir -p raw_old/$1; for k in ${B//,/ }; do cp raw/$1/$k.wav raw_old/$1/; done; SEED=7 TH=2 ../../env/dub/bin/python ../../dubgen.py $1 $B > check/$1_again.log 2>&1; TH=2 $P ../../dubcheck.py $1 $B > check/$1_2.txt 2>&1; fi
bash ../../dubfinish.sh $1 $2; echo; grep -h ^CHECK check/$1*.txt; tail -n 30 check/$1_2.txt 2>/dev/null
