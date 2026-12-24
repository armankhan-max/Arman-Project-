while pgrep -f tts/design.py >/dev/null; do sleep 2; done
cd /tmp/claude-0/s/326144756076/scratchpad/film && TTS_THREADS=4 python3 tts/make_vo.py > build/log/vo.log 2>&1
