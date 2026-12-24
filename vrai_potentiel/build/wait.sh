# wait.sh N_plates N_batches : returns when either is reached
cd "$(dirname "$0")/.."
while [ $(ls plates/*.json | wc -l) -lt $1 ] && [ $(grep -c "^== batch" build/log/vo.log) -lt $2 ]; do sleep 5; done
ls plates/*.json | wc -l; grep "^== batch" build/log/vo.log | tail -n 1; tail -n 1 build/log/vo.log | cut -c1-80; tail -n 2 build/log/queue.log; date
