cd "$(dirname "$0")/.."
while pgrep -f "sets/$1.py final" >/dev/null; do sleep 2; done
T=2 taskset -c 2,3 bash build/q.sh build/$2
