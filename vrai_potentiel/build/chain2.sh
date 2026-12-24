cd "$(dirname "$0")/.."
while [ ! -f build/vo.done ]; do sleep 1; done; rm build/vo.done
taskset -c 0,1 python3 tts/make_vo.py --ids a12 d01 k08 g18 g19 --redo --seed 2 --takes 3 > build/log/vo3.log 2>&1
touch build/vo.done
