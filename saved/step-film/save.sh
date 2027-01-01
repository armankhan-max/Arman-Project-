# copies everything that is new (no voice, no films) to the branch and pushes
R=/home/user/Arman-Project-/saved/step-film; B=~/glassgirl; mkdir -p $R/fl $R/films
cp -r $B/core $R/; cp $B/*.sh $B/floorgen.py $R/ 2>/dev/null; cp $B/*.py $B/youtube.txt $R/ 2>/dev/null
cp $B/fl/*.json $R/fl/; for f in $B/fl/*.png; do [ $(stat -c%s $f) -lt 20000000 ] && cp $f $R/fl/; done
for n in 1 2 3 4; do mkdir -p $R/films/step$n/shots; cp $B/films/step$n/shots/[A-Z]*.py $R/films/step$n/shots/; done; cp $B/films/step1/grid.py $R/films/step1/
find $R -name __pycache__ -prune -exec rm -rf {} +
cd /home/user/Arman-Project-; git add saved/step-film; git commit -qm "$1

Co-Authored-By: Claude Opus 5.6 <noreply@anthropic.com>
Claude-Session: https://claude.ai/code/session_018Px1zMWFe1DYT3vzipmUXJ"; git push -qu origin claude/fervent-faraday-y81x0l; git log --oneline | head -1
