# all parts one after another; finished shots are kept, so it can be started again at any time
cd ~/glassgirl; . env/picture/bin/activate
while pgrep -f "build.py render" >/dev/null; do sleep 3; done
for n in ${@:-1 2 3 4}; do cd ~/glassgirl/films/step$n; python anim/build.py render 1 4 > build/render.log 2>&1; done
echo done > ~/glassgirl/queue.done
