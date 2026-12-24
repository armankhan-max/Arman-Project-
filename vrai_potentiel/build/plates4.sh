cd /tmp/claude-0/s/326144756076/scratchpad/film
while kill -0 24833 2>/dev/null && kill -0 24832 2>/dev/null; do sleep 5; done
nice -n 5 python3 sets/kitchen.py --cams noon,noon_l,noon_r --spp 12 --threads 1 --res .6 --skip 1 > build/log/f_kitchen_noon.log 2>&1
THR=1 nice -n 5 python3 sets/wait.py final wide 10 > build/log/f_wait_wide.log 2>&1
