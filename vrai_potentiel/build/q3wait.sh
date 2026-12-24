cd "$(dirname "$0")/.."; while pgrep -f "build/q1.txt" >/dev/null; do sleep 3; done; bash build/q.sh build/q3.txt
