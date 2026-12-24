# usage: q.sh worker-queue-file  : each line "a|b set cams spp"
cd "$(dirname "$0")/.."
while read -r k s c n; do
 [ -z "$k" ] && continue; t=$(date +%s)
 if [ $k = a ]; then python3 sets/$s.py --cams $c --spp ${n:-12} --threads 2 --res .6 --skip 1 > build/log/p_$s.log 2>&1; else THR=${T:-2} python3 sets/$s.py final $c ${n:-10} > build/log/p_$s.log 2>&1; fi
 echo "$s $c rc=$? $(( $(date +%s)-t ))s" >> build/log/queue.log
done < "$1"
