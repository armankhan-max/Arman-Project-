# bash dubfix.sh LANG:NAME ... : hears every line, speaks wrong or cut lines again, keeps the better take, makes the mp3
cd ~/glassgirl/films/dub; export OMP_WAIT_POLICY=passive; P=~/glassgirl/env/listen/bin/python
for q in "$@"; do l=${q%%:*}; n=${q##*:}; while ! grep -q "^DONE $l" gen_$l.log; do sleep 5; done
grep -q ^ENDS check/${l}_end.txt 2>/dev/null || TH=2 $P ../../dubcheck.py $l > check/${l}_end.txt 2>&1
K=$(python3 - $l <<'X'
import re,sys
t=open(f'/root/glassgirl/films/dub/check/{sys.argv[1]}_end.txt').read(); e=re.search(r'^ENDS \S+ ?(.*)$',t,re.M).group(1).split(','); b=[k for k,v in re.findall(r"\('(\w+)', ([\d.]+)\)",t) if float(v)<.6]; print(','.join(sorted(set(x for x in e+b if x))))
X
); echo "$l keys $K"; mkdir -p takes/$l; for k in ${K//,/ }; do rm -f takes/$l/${k}_*; cp raw/$l/$k.wav takes/$l/../$k.$l.bak.wav; done
~/glassgirl/env/dub/bin/python - $l $K <<'X'
import sys,subprocess,os,shutil
l,K=sys.argv[1:3]; R='/root/glassgirl/films/dub/'; E={**os.environ,'SEED':'61','TH':'2'}; print(subprocess.run([sys.executable,'/root/glassgirl/dubgen.py',l,K],env=E,capture_output=True,text=True).stdout)
for k in K.split(','): shutil.copy(f'{R}raw/{l}/{k}.wav',f'{R}takes/{l}/{k}_61.wav'); shutil.move(f'{R}takes/{k}.{l}.bak.wav',f'{R}raw/{l}/{k}.wav')
X
TAKES=1 TH=2 $P ../../dubcheck.py $l $K > check/${l}_pick.txt 2>&1; bash ../../dubfinish.sh $l $n; echo "READY $l $n $(date +%T)"; done
