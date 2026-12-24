cd /tmp/claude-0/s/326144756076/scratchpad/film
a(){ nice -n 5 python3 sets/$1.py --cams $2 --spp ${3:-12} --threads 1 --res .6 --skip 1 > build/log/f_$1_${2%%,*}.log 2>&1; }
b(){ THR=1 nice -n 5 python3 sets/$1.py final $2 ${3:-10} > build/log/f_$1_${2%%,*}.log 2>&1; }
case $1 in
1) a wag f_nite,d_nite,hat_nite,odo,dash,deck; a lot wide,near,high; a suds wide,mid,mural,cot,cu,cu_r; a lot road,road_front,engine,belt,road_far,road_empty; a kitchen wide,table,cu_l,cu_r,day_wide,noon,noon_l,noon_r; b house wide,mid,cu; a wag f_sea,nohat_sea,d_sea,hat_sea;;
2) a work hall,hall_cu,brk,brk_l,brk_r,cake; a porch wide,mid,door,xmas,xwin; a walk wide,table,cu,cu_c,sign,line; a walk night; a suds low,phone,phone_n,win,sign,mural; a wag f_road,d_road,f_day,d_day,hat_day; b park mid; a bedroom wide,cu;;
3) a work bank,bank_c,bank_w,tyl,tyl_t,tyl_w; a work scam,scam_cu,lib,lib_cu; a beach wide,two,cu,egypt,egypt_w,paris,paris_w; a beach eve,eve_two; a suds wide_d,mid_d,cu_d,cu_rd; a hosp wide,bed,cu_pop,cu_you,hands; a shop wide,bench,cu_bench; b street wide,n_wide;;
esac
