cd ~/glassgirl; export PX=560 SPP=16 THR=2
g(){ python floorgen.py films/k7 $1 $2 $3 1.0 fl/$4.png > fl/$4.log 2>&1; }
(g morn wide -1.6,2.2,.1,2.0 morn; g kitchen_am am -2.2,2.2,.1,2.7 kit; g gym court -3.5,3.5,.5,2.5 gym; g dawn wide -7.5,-.5,1.0,3.2 dawn) &
(g bathm hall -4,1.2,-3.4,-2.2 hall; g town side -4,4,1.2,3.3 town; g oak mid -5,5,-1.1,1.0 oak; g elm side -2,6,1.2,3.4 elm) &
wait
