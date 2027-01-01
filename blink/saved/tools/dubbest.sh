# bash dubbest.sh LANG KEYS SEEDS : new takes after a text change, the best one is kept
cd ~/glassgirl/films/dub; export OMP_WAIT_POLICY=passive; mkdir -p takes/$1; for k in ${2//,/ }; do rm -f takes/$1/${k}_*; done
for s in ${3//,/ }; do TH=2 SEED=$s ~/glassgirl/env/dub/bin/python ../../dubgen.py $1 $2 2>&1 | grep slot; for k in ${2//,/ }; do cp raw/$1/$k.wav takes/$1/${k}_$s.wav; done; done
TAKES=1 TH=2 ~/glassgirl/env/listen/bin/python ../../dubcheck.py $1 $2
