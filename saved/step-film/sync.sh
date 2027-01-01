cd ~/glassgirl; for i in 1 2 3 4; do cp -r core/anim films/step$i/; cp core/_pp.py films/step$i/shots/; cp core/_step_old.py films/step$i/shots/_step.py; done
for i in 1 2 3 4; do cp core/_new.py films/step$i/shots/; mkdir -p films/step$i/old; [ -e films/step$i/old/A.py ] || cp ~/src/saved/step$i/shots/[A-Z].py films/step$i/old/; done
