cd /tmp/claude-0/s/326144756076/scratchpad/film
q(){ L=""; for c in ${2//,/ }; do [ -e build/la/$1_$c.png ] || [ -e plates/$1_$c.png ] || L="$L,$c"; done; [ -n "$L" ] && python3 sets/$1.py --test .2 --spp 4 --threads 1 --cams ${L#,} > build/log/q_$1.log 2>&1; }
(q lot high,road_far,road_empty; q suds cu,cu_r,cu_d,cu_rd,wide_d,mid_d,phone_n; q walk table,cu) &
(q wag f_road,f_day,d_day,d_sea,hat_day,hat_sea,nohat_sea,d_nite; q work brk_l,brk_r,bank_c,tyl_t,hall_cu,bank_w; q beach two,egypt_w,paris_w,eve_two) & wait
