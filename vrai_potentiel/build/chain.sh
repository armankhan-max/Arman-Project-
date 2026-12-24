cd "$(dirname "$0")/.."
while kill -0 15349 2>/dev/null; do sleep 2; done
taskset -c 0,1 python3 tts/make_vo.py --ids b09 e04 c03 g17 i20 --redo > build/log/vo2.log 2>&1
touch build/vo.done
