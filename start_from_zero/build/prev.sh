cd /tmp/claude-0/s/326144756076/scratchpad/film/sets
for s in kitchen shop hosp bedroom wait; do python3 $s.py --test .33 --spp 8 --threads 2 > ../build/log/p_$s.log 2>&1; done &
for s in street house park class lab; do THR=2 python3 $s.py test all 12 > ../build/log/p_$s.log 2>&1; done & wait
